# SNS-MASTER-R07 · Toplu denetim raporu (12.12.2026)

> Hazırlayan: Claude · Kapsam: SNS-KV-001, SNS-D011, SNS-D008, SNS-UI-006, SNS-D004 · İthalat 2.0 motoruna ve `HM.sayi` fonksiyonuna dokunulmadı; A1 Plus tasarımı ve kurumsal kimlik değişmedi.
> Bu dosya herkese açık depodadır; kişisel veri, erişim bilgisi veya özel istatistik içermez. Ekran görüntüleri depo dışındaki denetim paketindedir (`23-SNS-MASTER-R07-DENETIM-PAKETI.zip`).

## 0. Yayımlanan ve onay bekleyen işler

### Yayımlanan (canlı)

| Kod | Değişiklik | Commit | Test / kanıt |
|---|---|---|---|
| SNS-KV-001 | TR KVKK ve Çerezler ile EN/AR/FA gizlilik sayfalarında "Google Fonts" satırı kaldırıldı; "yazı tipleri sitenin kendi sunucusundan yüklenir" cümlesi eklendi; son güncelleme 12.12.2026 | `48e6b3f` | Yerel: 119 sitemap sayfasında yazı tipi isteği yalnız `/yazi-tipleri/`, harici istek yalnız `maps.google.com` (`/iletisim/`); 4 dilde "Google Fonts" metni yok. Canlı (Chrome, 12.12): yeni cümle ve tarih görünüyor, yazı tipleri `snsdanismanlik.com.tr/yazi-tipleri/` adresinden, harici alan adı yok. Geri dönüş dalı `yedek/2026-12-12-kv001-oncesi` |
| SNS-D011 | 2027 geçişi envanteri ve mimari öneri (yalnız belge) | `3bd594e` | `_belgeler/MEVZUAT-2027-GECIS.md`, `_belgeler/mevzuat-2027-parametre-envanteri.csv` |

### Onay bekleyen (uygulanmadı)

| # | Kod | Öneri | Tür |
|---|---|---|---|
| O-1 | KV-001 | Gizlilik metinlerine "cihazınızda saklanan işlevsel bilgiler" paragrafı (bkz. §1.3) | Hukuki metin |
| O-2 | KV-001 | Üçüncü taraf listesine Microsoft Forms (okuyucu soruları formu, dış bağlantı) ve GitHub Pages barındırma (sunucu kayıtları) eklenmesi | Hukuki metin |
| O-3 | KV-001 | EN metinde "only the cookieless measurement tool listed below" → iki araç listelendiği için çoğul | Hukuki metin (çeviri) |
| O-4 | D011 | `deger-artis` aracında 2027 için tahmini istisna (190.000 TL) ve 2026 tarifesine düşme kaldırılsın; 2027 tutarı ilan edilene kadar uyarı | Araç düzeltmesi |
| O-5 | D011 | Merkezî, tarih aralıklı parametre deposu ve "hesap yılı" seçimi (mimari öneri, §2) | Mimari |
| O-6 | D008 | Libya ülke rehberi TR taslağının yayımı (`taslak/libya-rehberi`, `4e78f03`) | İçerik yayını |
| O-7 | UI-006 | 768 px'de SNS Gündem başlığının kontrol düğmelerinin altına taşması | Hata düzeltmesi (CSS) |
| O-8 | UI-006 | 360 px'de `/iletisim/` e-posta adresinin kutudan taşması | Hata düzeltmesi (CSS) |
| O-9 | UI-006 | 360 px'de `/hakkimizda/` "Deneyim alanları" kartlarının sağdan kesilmesi | Hata düzeltmesi (CSS) |
| O-10 | UI-006 | Özgeçmişte Altıoklar Film tarihi: dört dilde "2008–2009"; TVS 2009'da başlıyor. Serdar Bey'in kaydına göre Altıoklar Ocak–Aralık 2008 ise "2008" ve TR özet satırında "2007 – 2008" olmalı | İçerik (teyit) |
| O-11 | UI-006 | EN/AR/FA sayfalarında telefon ve WhatsApp tıklanabilir bağlantı değil (TR'de `tel:` var); TR'de `tel:02124448887` ile `tel:+902124448887` iki biçim | İçerik |
| O-12 | UI-006 | EN/AR/FA mobil menüde ve alt sayfalarda Hesaplama Merkezi bağlantısı yok (yalnız ana sayfada "Calculation Centre (Turkish)") | Gezinme |
| O-13 | D004 | `llms.txt`: FA sayfaları "Ana sayfalar" grubunda da tekrar ediyor (derleyicide `/fa/` dışlaması eksik; tek satırlık düzeltme) | SEO (küçük) |
| O-14 | D004 | Article yapılandırılmış verisine `datePublished`; 40 araç ve 36 sayfada 160 karakteri aşan description; 79 sayfada 70 karakteri aşan title | SEO |
| O-15 | D004 | `sameAs` dillere göre farklı (TR: Google profili, Instagram, Facebook; EN: LinkedIn, X) ve TR'deki Instagram adresi `serdar.sarac2026` | SEO / kimlik |

## 1. SNS-KV-001 · Gizlilik ve çerez açıklamaları

### 1.1 Yapılan
- Dört dilde Google Fonts satırı kaldırıldı ve doğrulanmış olgu eklendi (yukarıdaki tablo). Diğer metin değişmedi.

### 1.2 Harici istek doğrulaması
- Yerel tarama (Playwright, 119 sayfa): yazı tipi istekleri `manrope-latin` ve `fraunces-latin` 119 sayfada; `jetbrains-mono-latin`, `noto-naskh-arabic-arabic`, `noto-naskh-arabic-latin` 17 sayfada; `jetbrains-mono-latin-ext` 1 sayfada; hepsi `/yazi-tipleri/`. `fonts.googleapis.com` / `fonts.gstatic.com` isteği **0**.
- Canlı (Serdar Bey'in Chrome'u): KVKK sayfasında kaynak alan adı yalnız `snsdanismanlik.com.tr`.

### 1.3 Mevcut açıklamalarla uyum kontrolü

| Kullanım | Kodda bulunan | Metindeki karşılığı | Değerlendirme |
|---|---|---|---|
| Cloudflare Web Analytics | Yalnız `snsdanismanlik.com.tr` alan adında ve otomasyon tarayıcısı değilken yüklenir; `?sayma=1` ile cihaz hariç tutulabilir | "çerez kullanmaz, ziyaretçiyi tanımlamaz" | Uyumlu. Canlıda bu tarayıcı "beni sayma" ayarlı olduğu için yükleme gözlenmedi |
| Metricool | `tracker.metricool.com/resources/be.js` (379 bayt) | "çerez kullanmaz, cihazınıza bilgi kaydetmez…" | Betikte `localStorage` ve `sessionStorage` kullanımı yok. Çerez kullanımı tarayıcı aracının maskelemesi nedeniyle bu oturumda doğrulanamadı; metin değiştirilmedi. Serdar Bey'in tarayıcı geliştirici araçlarıyla bir kez bakması önerilir |
| localStorage `sns-sayma` | Büro cihazlarını istatistikten çıkarma | Yok | İşlevsel; O-1 kapsamında açıklanabilir |
| localStorage `kur-kapat` | Kur bandını 30 gün kapatma tercihi | Yok | İşlevsel; O-1 |
| localStorage `sns-ihracat-belge-v1` | İhracat belgeleri aracında girilen fatura, alıcı, banka bilgileri ziyaretçinin tarayıcısında saklanır; sunucuya gitmez | Yok | **Açıklanması önerilir** (kişisel veri içerebilir; cihazda kalır) — O-1 |
| sessionStorage `hm-aktar` | Araçlar arası aktarım, en çok 10 dakika, okununca silinir | Yok | İşlevsel; O-1 |
| sessionStorage `sns-lg` | Logo animasyonunun oturumda bir kez oynaması | Yok | İşlevsel; O-1 |
| Microsoft Forms | Okuyucu soruları sayfasında dış bağlantı (`forms.cloud.microsoft`) | §2'de anlatılıyor; üçüncü taraf listesinde yok | O-2 |
| Google Haritalar | `/iletisim/` ve TR ana sayfa iletişim bölümünde iframe | Listede var | Uyumlu |

O-1 için önerilen TR metin (onaya): "Sitenin bazı işlevleri, tercihlerinizi ve girdiğiniz bilgileri yalnız kendi tarayıcınızda saklar: kur bandını kapatma tercihi, ihracat belgeleri aracına girdiğiniz bilgiler, araçlar arasında aktarılan tutarlar (en çok 10 dakika) ve büro cihazlarının istatistikten çıkarılması. Bu bilgiler sunucumuza veya üçüncü taraflara gönderilmez; tarayıcınızın site verilerini silerek kaldırabilirsiniz."

## 2. SNS-D011 · 2027 mevzuat geçişi

Ayrıntı: `_belgeler/MEVZUAT-2027-GECIS.md`. Özet: 54 araç incelendi; 20'si her yıl değişen değer içeriyor, 24'ü yalnız kanun/karar ile sabit oran, 10'u mevzuat parametresi içermiyor. 38 parametre (17 yıllık ilan, 14 sabit oran, 2 tarihli liste, 5 arayüz/veri tazeliği). 19 parametre birden çok dosyada elle yazılı (kurumlar vergisi oranı 15 araçta). 2027 geçişinde 15 yazı/sayfa güncellenecek. Tahmini 2027 değeri yayımlanmadı; mevcut tek tahmin (`deger-artis`) O-4 olarak onaya sunuldu. Mimari öneri: tarih aralıklı tek parametre deposu, derlemede gömme, hesap yılı seçimi, "ilan edilmedi" durumu, tahmin girişini engelleyen test (O-5).

## 3. SNS-D008 · Libya ülke rehberi (taslak)

- Dal: `taslak/libya-rehberi` (`4e78f03`), adres `/uluslararasi-ticaret/libya/`. Canlıda yok (12.12 kontrolü: 404).
- Yapı: `ULKE-REHBERI-MIMARISI.md` §2'deki bölümler (Kısaca, ticaret ilişkisi, ödeme ve tahsilat, döviz ve kur, Libya'da ithalat şartları, Türkiye tarafı, vergi anlaşmaları, muhasebe, kararlar tablosu, kontrol listesi, SSS, kaynaklar, ilgili araçlar).
- İçerik kaynağı: 06.12.2026'da yayımlanan ve ChatGPT denetiminden geçen Libya yazısı. Yeni kaynak taraması yapılmadı. Her karar satırında doğrulama düzeyi (resmî metin / resmî açıklama / arşiv + basın) yazılı.
- Bütünleştirilen bağlantılar: Libya yazısı (bölüm çapalarıyla), Incoterms, FOB/CIF, ihracat belgeleri, packing list, konteyner, taşıma karşılaştırma, kur farkı (VUK 280), kur dönüşümü, ihracatta vergisel avantajlar, ÇVÖA rehberi.
- Sayfaya **alınmayanlar** (doğrulanmadı): TCMB İhracat Genelgesi md. 8/4–8/5 Libya'ya özel kabul yolları (güncel resmî metin okunmadı); Karar 428 tutarları; Türkiye–Libya çifte vergilendirme anlaşmasının durumu (sayfada "doğrulanmadı" diye yazılı); ticaret istatistikleri (bölüm boş bırakıldı); paralel piyasa kuru (verilmez).
- Kontrol: iç bağlantı ve çapa kırığı 0; 390 ve 1440 px'de yatay taşma yok.
- Yayın sırasında yapılacaklar (onaydan sonra): taslak uyarısının kaldırılması; Article/Breadcrumb/FAQPage yapılandırılmış verisi (mimari §5); ana sayfa haritasında LBY bağlantısının rehbere yönlendirilmesi (`ui_a1plus.py` `REHBER`); Libya yazısından rehbere bağlantı.
- Zaman duyarlı noktalar: PTS geçiş dönemi 31.12.2026'da bitiyor; %35 satış 31.01.2027'ye kadar; 555 sayılı izin 31.03.2027'ye kadar.

## 4. SNS-UI-006 · Mobil ve dil denetimi

Yöntem: yerel derleme, Playwright; TR (ana sayfa, Hesaplama Merkezi, Hakkımızda, İletişim, Uluslararası ticaret), EN/AR/FA (ana sayfa, about, contact, international, services) × 360, 390, 768, 1024, 1440 px = **100 kontrol**; ek olarak menü açma, taşma ayrıntısı ve içerik karşılaştırması.

| Kontrol | Sonuç |
|---|---|
| Sayfa düzeyinde yatay kaydırma | 0 / 100 |
| JavaScript hatası | 0 |
| Mobil menü | TR: "Menü" düğmesi açılıyor, Hizmetler…Hakkımızda akordeon, Hesaplama Merkezi öne çıkarılmış. EN/AR/FA: açılıyor, 7 bağlantı (Hesaplama Merkezi yok → O-12) |
| RTL | AR ve FA `dir="rtl"`, `lang` doğru; menü, kur bandı ve gündem bandı aynalanmış; dil seçici sırası FA AR EN TR |
| Metin taşması | 3 gerçek bulgu: O-7 (768 px gündem başlığı TR/EN'de kontrol düğmelerinin altına giriyor, AR'de tarih kırpılıyor), O-8, O-9. Ana sayfa 360 px hizmet kartlarındaki ilk ölçüm giriş animasyonundan kaynaklı geçici; sonraki ölçümde taşma yok |
| Hesaplama Merkezi erişimi | TR: menü, ana sayfa düğmesi ve tüm sayfalar. EN/AR/FA: yalnız ana sayfadaki "Calculation Centre (Turkish)" düğmesi |
| Döviz kuru bandı | 4 dilde ana ve alt sayfalarda görünüyor. TR `/uluslararasi-ticaret/`, `/medya-film-dizi/`, `/yat-tekne/` sayfalarında bant yok (A1 Plus kapsamı 116 sayfa; tasarım kararı olarak not edildi) |
| Dil geçişleri | Sayfalardaki 21 farklı dil bağlantısı hedefinin tamamı 200 |
| Farsça mesleki unvan | Başlık: "سردار ساراچ · حسابدار رسمی و مشاور مالی"; ana sayfa H1: "دفتر حسابداری رسمی در استانبول". Bekleyen öneri ("دفتر حسابدار رسمی") Serdar Bey kararında |
| Özgeçmiş tarihleri | Dört dil kendi içinde tutarlı (AFM 2000–2006, MV Holding 2007, Altıoklar 2008–2009, TVS 2009–2024); Altıoklar bitişi TVS başlangıcıyla çakışıyor → O-10 |
| İletişim bağlantıları | TR: `tel:` (iki biçim), `mailto:` ×2, harita (3 biçim). EN/AR/FA: `mailto:` ×2 ve yol tarifi; telefon/WhatsApp metin olarak → O-11 |

Ekran görüntüleri (pakette): 4 dil × 5 genişlik ana sayfa; 360/768 menü açık; 390 px alt sayfa tam boy; bulgu yakın planları (`ui006-gundem-768.png`, `ui006-tr-menu-eposta.png`, `tr-hakkimizda-kart-360.png`).

## 5. SNS-D004 · SEO, AEO ve GEO denetimi

### 5.1 Mevcut durum

| Başlık | Durum |
|---|---|
| Sitemap | 119 adres; hepsinde `lastmod`; Libya taslağı yok |
| robots.txt | `User-agent: * Allow: /` + sitemap; yapay zekâ tarayıcıları için ayrı kural yok (hepsine açık) |
| Sunucu | GitHub Pages doğrudan (yanıt başlığı `server: GitHub.com`; Cloudflare vekili yok) → CDN düzeyinde bot engeli yok |
| llms.txt | Var (150 satır; ana sayfalar, EN, AR, FA, yazılar, 54 araç) |
| Canonical | 119/119 tek ve kendi adresi |
| hreflang | 32 sayfada 5'li set (TR/EN/AR/FA + x-default); 87 yalnız-TR sayfada yok (doğru) |
| Yapılandırılmış veri | AccountingService 12, Article 28, WebApplication 54, BreadcrumbList 54, FAQPage 6; hata 0; Hakkımızda'da Person + EducationalOccupationalCredential |
| Yazar ve yetkinlik | Article ve WebApplication kayıtlarında yazar Serdar Saraç, Serbest Muhasebeci Mali Müşavir; oda sicil ve ruhsat bilgisi Hakkımızda'da |
| Güncelleme tarihleri | Bütün yazılarda `dateModified` ve görünür "Son güncelleme"; `datePublished` yok |
| İç bağlantılar | Kırık 0 (UI-008 raporu); 8 sayfa en çok 1 sayfadan bağlantı alıyor (cek-senet-iskonto, kredi-erken-kapama, faktoring, kira-stopaj, kredi-hesaplama, leasing-kredi, ortulu-sermaye, diger-sektorler) |
| Başlık / açıklama | Yinelenen title yok; 79 title 70 karakteri, 76 description 160 karakteri aşıyor (40'ı araç) |

### 5.2 Eksikler
1. `llms.txt` FA sayfalarını iki grupta listeliyor (O-13).
2. `datePublished` yok; ilk yayım tarihi arama motorlarına ve yapay zekâ özetlerine iletilmiyor (O-14).
3. Uzun title/description (O-14): araç başlıklarında yıl ve madde numaraları birikmiş; arama sonuçlarında kesiliyor.
4. `sameAs` dil sürümleri arasında farklı ve TR'de eski Instagram adı (O-15).
5. EN/AR/FA'dan araçlara erişim zayıf (O-12); araçlar yalnız TR.
6. Az bağlantı alan 8 sayfa (özellikle finansman araçları).

### 5.3 Ülke ve sektör bazlı içerik boşlukları
- Ana sayfa hedef pazar haritasındaki 9 ülkeden (Libya, Mısır, Lübnan, Irak, İran, S. Arabistan, Katar, BAE, Birleşik Krallık) yalnız Libya'nın içeriği var. Planlı sıra: Libya → Katar → Irak (mimari §6).
- EN/AR/FA'da 2 yazı var (şirket kurma, ihracat teşvikleri); hizmet ihracatı, KDV iadesi ve ithalat maliyeti konularında yabancı dil içerik yok.
- Sektör sayfaları (medya-film-dizi, yat-tekne) için yazı sayısı az; yat/tekne konusunda yazı yok.

### 5.4 Öneriler (onaysız uygulanmadı)
1. O-13 (tek satır) ve O-14 `datePublished` (yazı meta verisine `yayin` alanı) — düşük risk, hızlı.
2. Araç title/description sadeleştirmesi: önce en çok gösterim alan 10 araç (Search Console verisiyle seçilerek).
3. `sameAs` setini tek listede birleştirme (TR/EN/AR/FA aynı): LinkedIn, X, Instagram (yeni kurumsal hesap), Facebook, Google profili.
4. Finansman araçlarını ilgili yazılara ve Hesaplama Merkezi kategorilerine bağlama.
5. Katar ve Irak rehberleri (mimari hazır), ardından EN/AR sürümleri.
6. robots.txt'te yapay zekâ tarayıcılarına açık izin satırları isteğe bağlı (bugün zaten açık); bir değişiklik gerekmiyor.

## 6. Test ve kanıt özeti

| İş | Test | Sonuç |
|---|---|---|
| KV-001 | 119 sayfa harici istek taraması; 4 dil metin kontrolü; canlı Chrome kontrolü | Harici yazı tipi 0; metin doğru; canlı doğru |
| D011 | 54 araç dosyası, 22 TR yazı, EN/AR/FA yazılar, bülten tabloları | 38 parametre, CSV ile aynı |
| D008 | İç bağlantı/çapa, 390/1440 taşma | Kırık 0, taşma yok |
| UI-006 | 100 sayfa × genişlik kontrolü + menü + ayrıntı ölçümleri | Sayfa taşması 0, JS hatası 0, 3 öğe taşması |
| D004 | 119 sayfa canonical/hreflang/JSON-LD/title/description taraması; canlı robots, sunucu başlıkları | Hata 0; eksikler §5.2 |
