# SNS-MASTER-R08 haftalık durum raporu

> Tarih: 19.12.2026 (Cumartesi) · Hazırlayan: Claude · Denetim: ChatGPT · Karar: Serdar Bey
> Kapsam: 12.12.2026 R08 kontrol noktasından bugüne. **Bu rapor için yeni kod yazılmadı; canlı motor, `HM.sayi` ve A1 Plus tasarımı değişmedi.**
> Herkese açık depodadır: özel LinkedIn sayıları, erişim bilgisi ve kişisel bilgi içermez (LinkedIn ayrıntısı özel takip dosyasında).

---

## 1. R08 sonrası commit ve canlı yayınlar

Ana dal `main`, R08 kontrol noktası `9c698ef` (12.12.2026) sonrası:

| Tarih (TR) | Commit | Tür | İçerik | Yayın / CI |
|---|---|---|---|---|
| 14.12 17:41 | `f7a69c1` | Bot | TCMB kurları — yalnız `kurlar.json` (sayfa derlemesi denetimden geçmedi; sebep aşağıda) | Pages başarılı |
| 14.12 | `029d751` | Düzeltme | `deger-artis` git tarihi ile derleme tarihi uyuşmazlığı giderildi; 14.12 kur bandı tüm sayfalara | Pages başarılı |
| 14.12 | `e64beb9` | Belge | ONERI kaydı: 14.12 bot denetimi ve Metricool kontrolü | — |
| 16.12 09:08 | `bc7e674` | Bot | 15.12 bülteni (GitHub zamanlaması gecikmeli çalıştı) — kurlar + sayfa bandı | Pages başarılı |
| 17.12 00:25 | `6ec4585` | Bot | 16.12 bülteni — kurlar + sayfa bandı | Pages başarılı |
| 17.12 21:05 | `0863b22` | Bot | 17.12 bülteni — kurlar + sayfa bandı | Pages başarılı |
| 18.12 20:54 | `7e8228a` | Bot | 18.12 bülteni — kurlar + sayfa bandı | Pages başarılı |
| 19.12 | `dec232b` | Düzeltme | **SNS-UI-005** kur bandı güncellik kuralı (TCMB iş günü), sekmeye dönüşte yeniden okuma, bot yedek zamanlamaları | Pages 50478067665 başarılı · geri dönüş `yedek/2026-12-19-ui005-oncesi` = `7e8228a` |
| 19.12 | `cc186ed` | Belge | SNS-UI-005 kaydı, SNS-UI-009 açıldı | — |
| 19.12 | (bu commit) | Belge | Bu rapor, proje tablosu güncellemesi, 2027 envanterinde P-08 satırı düzeltmesi | — |

Taslak dallar (canlıda değil): `taslak/libya-rehberi` `4e78f03` (12.12), `taslak/ithalat-2.0-regresyon` `a23e673` (12.12) — 12.12'den bu yana değişmedi.

**Canlıya çıkan kullanıcıya görünür değişiklik:** yalnız günlük kur bantları (bot) ve SNS-UI-005 kur bandı davranışı. Başka içerik, tasarım ya da hesaplama değişikliği yayımlanmadı.

## 2. Ana proje takip tablosu (19.12.2026)

| Kod | Konu | Durum | Son işlem |
|---|---|---|---|
| SNS-UI-001 | A1 Plus kurumsal tasarım | ✅ Yayında | 11.12.2026 |
| SNS-UI-001 / kur | Kur botunun güncel HTML üretmesi | ✅ İlk gerçek yeniden üretim 14.12'de denetlendi (ilk denemede derleme tarihi hatası, `029d751` ile düzeltildi); 15–18.12 bültenleri sorunsuz | 18.12.2026 |
| SNS-UI-005 | Kur bandı güncelliği | ✅ Yayında | 19.12.2026 |
| SNS-UI-006 | Mobil ve dil denetimi | ✅ Düzeltmeler yayında · Farsça unvan ve TR `tel:` biçimi ertelendi | 12.12.2026 |
| SNS-UI-008 | Yerel yazı tipleri | ✅ Yayında | 11.12.2026 |
| SNS-UI-009 | Hakkımızda profil fotoğrafı kadrajı | 🕓 Orijinal yüksek çözünürlüklü fotoğraf bekleniyor; değişiklik yok | 19.12.2026 |
| SNS-KV-001 | Gizlilik/çerez metinleri | ✅ Google Fonts satırı yayında · O-1…O-3 ve Metricool çerez araştırması ertelendi | 12.12.2026 |
| SNS-D002 | Libya yazısı | ✅ Yayında | 06.12.2026 |
| SNS-D008 / Öneri 1 | Libya ülke rehberi (TR) | ⏸ Taslak hazır, yayımlanmadı, ertelendi | 12.12.2026 |
| SNS-D003 / D007 | İthalat Maliyeti 2.0 | 🕓 ChatGPT'nin beş araştırma dosyası bekleniyor | 12.12.2026 |
| SNS-D007-28 | Tutarların URL'den kaldırılması | ✅ Yayında | 11.12.2026 |
| SNS-D011 | 2027 mevzuat geçişi | 🔄 Envanter + O-4 tamam · mimari (O-5) ertelendi · 2027 değerleri ilan bekliyor | 19.12.2026 (belge düzeltmesi) |
| SNS-D004 | SEO / AEO / GEO | 🔄 Denetim + llms.txt tamam · O-14, O-15 ertelendi | 12.12.2026 |
| SNS-R07-GS | R07 gün sonu düzeltmeleri | ✅ Yayında | 12.12.2026 |
| Öneri 8 | Test trafiği ayrıştırması | ✅ Uygulandı · 10.12 sıfır ve 11.12 düşük veri Metricool'da düzelmedi | 14.12.2026 |
| SNS-LI-001 | LinkedIn profili | 🕓 Mobil göz kontrolü (Serdar Bey) · 04.01.2027 ölçümü planlı | 05.12.2026 |
| G-2026-01 | Libya LinkedIn duyurusu | ✅ Yayımlandı · 7 günlük ölçüm alındı · 30 günlük ölçüm 06.01.2027 | 14.12.2026 |

## 3. 14 Aralık ölçümleri

**Kur botu (14.12):** 14.12 bülteni geldi ama ilk çalıştırma yalnız `kurlar.json` kaydetti; sebep: `7e20431` commit'inde, commit'ten önce alınmış bir derleme kaydedilmişti ve `deger-artis` sayfasının git tarihi ile derleme tarihi uyuşmuyordu; denetim betiği (`kur_derleme_denetimi.py`) bunu doğru biçimde durdurdu. `029d751` ile düzeltildi. Ders: kaynak değişikliğinden sonra commit'in ardından yeniden derleyip 0 fark doğrulanır.

**LinkedIn G-2026-01 (7 gün):** gösterim ve erişim düşük, etkileşim yok; bağlantı tıklaması yok. Sayılar özel takip dosyasındadır (depo dışı).

**Metricool web (07–13.12, brand 8444078):**
- LinkedIn kaynaklı ziyaret yok; Libya yazısı bu dönemde 0 görüntüleme.
- Kaynaklar: doğrudan 24, Bing 2, Google 2, Yahoo 2.
- Günlük görüntüleme / ziyaret / ziyaretçi: 07.12 8/7/7 · 08.12 5/4/4 · 09.12 7/3/3 · **10.12 0/0/0 (düzelmedi)** · **11.12 8/3/3 (düşük, düzelmedi)** · 12.12 14/6/6 · 13.12 2/2/2.
- 10–11.12 boşluğu Metricool tarafında kaldı; bu iki gün dönem karşılaştırmalarında "eksik veri" olarak işaretlenmeli.

## 4. 15 Aralık haftalık mevzuat taraması

- Zamanlanmış görev "SNS mevzuat taraması" 15.12.2026 07:41'de çalıştı (son tetiklenme kaydı 15.12 04:41 UTC). Görev ayrı bir oturumda çalışır ve raporunu doğrudan Serdar Bey'e gönderir; **içeriği bu oturumdan görünmüyor**. Bir sonraki çalışma: 22.12.2026 07:41.
- Bu rapor için ayrıca yapılan kontrol (19.12): 10.12 sonrası TÜRMOB/İSMMMO'da sitedeki bir bilgiyi doğrudan değiştiren yeni düzenleme bulunamadı. Haftanın ilgili başlıkları:
  - TÜRMOB 08.12.2026/135 — 2027 defter tutma hadleri (%27,83 ile **hesaplanmış** tutarlar; TÜRMOB'un 14.12 duyurusuna göre resmî tebliğ henüz yayımlanmadı).
  - TÜRMOB 10.12.2026/136 — 01.01.2017 öncesi GSS prim borçlarının silinmesi.
  - TÜRMOB 10.12.2026/137 — 6111 sayılı Kanun teşvikinden yararlanma süresi 31.12.2028'e uzatıldı.
  - İSMMMO 10.12.2026 — e-defter ve tekdüzen hesap planı kapsamındaki cezalar duyurusu.
- **Risk:** sitedeki duyuru akışı (`duyurular.yml`) her gün başarıyla çalışıyor ama 10.12'den beri "değişiklik yok" diyor (TÜRMOB 9 kayıt, İSMMMO yalnız 1 kayıt). TÜRMOB'un 10.12 sonrası yeni sirküler yayımlamamış olması mümkün; ancak İSMMMO'dan yalnız 1 kayıt okunması ayrıştırıcının sayfa yapısına takıldığını düşündürüyor. Doğrulanmadı; kod değişikliği yapılmadı.

## 5. 16 Aralık Apple İşletme kontrolü

- Görev 16.12.2026 10:41'de tetiklendi, ancak sonucu bu oturuma 18.12'de ulaştı; tarayıcıda business.apple.com oturumu kapalıydı (giriş sayfası). Giriş Serdar Bey'e ait olduğundan kontrol orada durduruldu. **Konum incelemesinin sonucu bilinmiyor.** Serdar Bey Apple hesabına giriş yaptığında salt okuma olarak tekrar bakılabilir.

## 6. Resmî olarak ilan edilmiş 2027 vergi ve SGK parametreleri (19.12.2026 itibarıyla)

| Parametre | Durum | Dayanak |
|---|---|---|
| 2026 yeniden değerleme oranı (2027'de uygulanacak maktu had, harç ve cezaların artış oranı) | ✅ **%27,83 ilan edildi** | 599 Sıra No.lu VUK Genel Tebliği, RG 24.11.2026 / 33440 |
| MTV, maktu harç ve maktu damga vergisi 2027 tutarları | ❌ İlan edilmedi (2026'da Cumhurbaşkanı kararıyla %25,49 yerine %18,95 uygulanmıştı; bu yıl da ayrı karar çıkabilir) | — |
| 2027 gelir vergisi tarifesi | ❌ İlan edilmedi (basındaki 240.000 / 500.000 / 1.900.000 / 6.700.000 rakamları **hesaplama**, resmî değil) | GV Genel Tebliği bekleniyor |
| 2027 asgari ücret | ❌ İlan edilmedi (Tespit Komisyonu 9 ve 15.12'de toplandı, rakam çıkmadı) | — |
| SGK taban/tavan, SGK istisnaları, işsizlik ödeneği tavanı | ❌ Asgari ücrete bağlı, ilan edilmedi | — |
| Defter tutma hadleri 2027 | ❌ Resmî tebliğ yok (TÜRMOB 135 hesaplaması mevcut) | VUK genel tebliği bekleniyor |
| Binek araç sınırları, konut kira istisnası, değer artış istisnası, beyan sınırları 2027 | ❌ İlan edilmedi | GV Genel Tebliği bekleniyor |
| Fatura düzenleme sınırı / KDV tevkifat sınırı 2027 | ❌ İlan edilmedi | VUK genel tebliği bekleniyor |
| Kıdem tazminatı tavanı (01.01.2027) | ❌ İlan edilmedi | — |

Sitede hiçbir 2027 değeri tahminle yayımlanmadı; `deger-artis` 2027 satışlarında "Hesaplanamıyor" diyor (O-4). İlanlar geldikçe `mevzuat-2027-parametre-envanteri.csv` P kodlarıyla güncelleme yapılacak (17 yıllık parametre bekliyor). Ocak başı yoğun güncelleme gerektirecek; 06.01.2027 rakam kontrolü görevi planlı.

## 7. Libya ülke rehberi taslağı

- Dal `taslak/libya-rehberi` `4e78f03` (12.12.2026), yol `/uluslararasi-ticaret/libya/`, **canlıda değil** (404).
- 12.12 kararıyla haftaya ertelendi; ChatGPT birincil kaynak denetimi ve Serdar Bey onayı bekleniyor. Doğrulanmamış mevzuat yayımlanmayacak; mevcut Libya yazısı ve adresi korunuyor.
- Zaman hassas tarihler (taslakta geçen; yayından önce yeniden doğrulanmalı): PTS kayıt 31.12.2026, %35 uygulaması 31.01.2027, 555 sayılı düzenleme 31.03.2027. Bu tarihler geçtikçe taslağın bazı bölümleri eskiyecek.

## 8. İthalat 2.0 revizyon planı ve regresyon dalı

- Plan: `ITHALAT-2.0-REVIZYON-PLANI.md` R04 aşama 1–5 işlendi (son: `ad514ee`, 2014/6852 md. 1/2 notu). D007-13…42: 28 kabul, 2 kapsam notuyla kabul, itiraz yok.
- Takip kalemleri (§10 ana durum sütunu, 19.12'de sayıldı): 17 = ✅ 1 · 🟡 7 · 🔎 9. Önceki kayıtlarda geçen "✅1/🟡8/🔎10" alt kalemleri de sayıyordu; ana kalem sayımı budur.
- Regresyon dalı `a23e673` (12.12'den beri değişmedi), 19.12'de yeniden çalıştırıldı:

| Test kümesi | Eşlik (JS = Python) | Hedefe uygun sonuç |
|---|---|---|
| Sayı ayrıştırıcı | 48/48 | 17/48 (bugünkü motor, 2.0 hedefine göre) |
| İthalat motoru R-01…R-05 | 5/5 | 5/5 |
| KKDF 2018/4 örnekleri | — | 2/2 (taslak) |
| KKDF transfer zamanlaması | — | 17/17 (kesin karar 0) |
| Finansman tarih sınırları / kıst / emtia | — | 26/26 (taslak) |
| KKDF kur önerisi | — | 8/8 (kesin değil) |
| KKDF transfer iptali | — | 8/8 (gecikme/ceza hesaplanmaz) |

- Canlı motor ve `HM.sayi` değişmedi. ChatGPT'nin beş araştırma dosyası (KKDF, ithalat KDV'si, muhasebe/maliyet sınıflandırması, gümrük vergileri ve kıymet, bağımsız matematik ve yazılım denetimi) ve toplu uygulama talimatı bekleniyor.

## 9. Açık SEO / GEO / KVKK / mobil kalemleri

| Kalem | Konu | Durum |
|---|---|---|
| O-1 | Gizlilik metinlerine "cihazınızda saklanan işlevsel bilgiler" (localStorage/sessionStorage) paragrafı | Ertelendi · hukuki metin, onay gerekir |
| O-2 | Üçüncü taraf listesine Microsoft Forms ve GitHub Pages | Ertelendi · onay gerekir |
| O-3 | EN gizlilik metninde tekil/çoğul düzeltmesi | Ertelendi · onay gerekir |
| — | Metricool'un çerez kullanımı | Doğrulanmadı (tarayıcıda sayım betiği izin sınıflandırıcısınca reddedildi; aşılmadı) |
| O-5 | Merkezî parametre deposu ve hesap yılı seçimi | Ertelendi |
| O-6 | Libya rehberi yayını | Ertelendi |
| O-14 | `datePublished`; 40 araç + 36 sayfada >160 karakter description; 79 sayfada >70 karakter title | Ertelendi |
| O-15 | `sameAs` dillere göre farklı; TR'de Instagram adresi `serdar.sarac2026` | Ertelendi · kimlik tutarlılığı riski |
| UI-006 kalanı | Farsça mesleki unvan; TR'de iki `tel:` biçimi | Ertelendi |
| SNS-UI-009 | Profil fotoğrafı kadrajı | Fotoğraf bekleniyor |
| Tamamlananlar | O-4, O-7, O-8, O-9, O-10, O-11 (EN/AR/FA bağlantıları), O-12, O-13 | 12.12.2026 yayında |

## 10. Bugünkü kur bandı düzeltmesi ve bekleyen profil fotoğrafı

**SNS-UI-005 (`dec232b`, yayında):**
- Bildirilen durum: Hakkımızda'da "11.12.2026 (güncel değil)". Depo ve canlı veri doğruydu (116/116 sayfa 18.12.2026); görünen eski kopya büyük olasılıkla 14.12 öncesinden kalan açık/geri yüklenmiş sekme veya tarayıcı önbelleğiydi. Eski kural 6 günden eski bülteni "güncel değil" sayıyordu.
- Düzeltme: "güncel değil" uyarısı artık yalnız bülten **2 veya daha fazla TCMB iş günü** eskiyse (hafta sonu ve 2026–2027 resmî tatilleri sayılmaz); `kurlar.json` önbelleksiz okunuyor; sekmeye geri dönüldüğünde (bfcache veya 30 dakikadan uzun arka plan) yeniden okunuyor; bot için iki yedek zamanlama (`20 15 * * 1-5`, `20 6 * * 2-6` UTC).
- Kanıt (19.12'de yeniden çalıştırıldı): bant testi 0 hata (4 dil, hafta sonu, tatil, yılbaşı senaryoları); `kur_onceki_testi` 0 hata; derleme denetimi geçti (bülten 18.12.2026); 54 araç birebir; Pages 50478067665.
- İzleme: yedek zamanlamaların 21–23.12'de çalıştığı ve mükerrer commit üretmediği gözlenecek.
- Not: depo dışı kaynakların bu oturumdan canlı siteye doğrudan erişimi kapalı (vekil 403); canlı kontrol 19.12'de Chrome üzerinden yapılmıştı.

**SNS-UI-009:** sitedeki görsel 360×360 ve zaten sıkı kırpılmış; ekler, Google Drive ve cihazda orijinal bulunamadı. Uzaklaştırma için daha geniş kadrajlı orijinal gerekli. Gelince önce/sonra yan yana onaya sunulacak; şimdiye kadar değişiklik yok.

## 11. Yeni bulunan hatalar ve riskler

| # | Bulgu | Etki | Öneri |
|---|---|---|---|
| R-1 | `MEVZUAT-2027-GECIS.md` ve CSV'de P-08 satırı hâlâ "2027 tahmini 190.000 · Tahmin yayında" diyordu; O-4 ile 12.12'de kaldırılmıştı | Belge tutarsızlığı (canlı araç doğru) | **Bu commit'te belge düzeltildi** |
| R-2 | Duyuru akışı 10.12'den beri değişmedi; İSMMMO yalnız 1 kayıt | Gündem bandında eski duyurular kalabilir | Ayrıştırıcı denetimi (onayla, ayrı iş) |
| R-3 | GitHub zamanlamaları gecikebiliyor (15.12 bülteni 16.12 sabahı işlendi) | Bant bir gün eski kalabilir | Yedek zamanlamalar eklendi; 21–23.12 gözlem |
| R-4 | Metricool 10–11.12 veri boşluğu kalıcı | Dönem karşılaştırmaları | "Eksik veri" işaretiyle raporla |
| R-5 | 2027 parametreleri Ocak başında yoğun güncelleme gerektirecek; `deger-artis` 2027 satışını hesaplamıyor | Ocak'ta eski/eksik hesap riski | İlanlar geldikçe P kodlarıyla güncelleme; 06.01.2027 kontrol görevi |
| R-6 | Libya taslağındaki tarihler (31.12.2026, 31.01.2027, 31.03.2027) yaklaşıyor | Taslak eskiyor | Yayın kararı veya tarih güncellemesi |
| R-7 | Apple İşletme oturumu kapalı | Konum durumu bilinmiyor | Serdar Bey girişinden sonra salt okuma kontrol |
| R-8 | `youtube.com/@serdarsaracsmmm` şu an şahsi kanala (@serdarsarac.kisisel) çözülüyor | Mesleki kimlik karışıklığı | Ad/kullanıcı adı değişikliği Serdar Bey onayıyla |
| R-9 | TR `sameAs` içinde `serdar.sarac2026` Instagram adresi | Kimlik tutarlılığı | O-15 ile birlikte |
| R-10 | LinkedIn duyurusunun erişimi düşük, siteye yönlendirme yok | Tanıtım verimi | 30 günlük ölçümden sonra karar |
| R-11 | Eski deneme dalı `deneme/ui008-ipucu` (`b8f4386`) duruyor | Düzen | Onayla silinebilir (geri alınamaz işlem; şimdilik dokunulmadı) |
| R-13 | ONERI kayıtlarında İthalat 2.0 takip sayımı "✅1 / 🟡8 / 🔎10" (toplam 19) yazılmış; ana kalem sayımı ✅1 / 🟡7 / 🔎9 = 17 | Kayıt tutarsızlığı (içerik etkisi yok) | Bu raporda düzeltildi; eski kayıtlar tarihçe olarak korunur, ONERI'ye düzeltme notu eklendi |
| R-12 | GitHub Actions Node.js 20 kullanım dışı uyarısı (`actions/checkout@v4`) | Şimdilik yalnız uyarı | İleride sürüm güncellemesi (ayrı iş) |
