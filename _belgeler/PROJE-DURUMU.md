# SNS ana proje durum tablosu

> Son güncelleme: 19.12.2026 · Ana takip sürümü: **SNS-MASTER-R08** (12.12.2026 kontrol noktası; 19.12.2026 haftalık durum raporu: `SNS-MASTER-R08-DURUM-RAPORU.md`) · Toplu denetim: `SNS-MASTER-R07-DENETIM-RAPORU.md`
> Bu dosya herkese açık depodadır: müşteri adı, özel LinkedIn istatistikleri, erişim bilgisi ve kişisel bilgi içermez.
> Ayrıntılı karar kaydı: `ONERI-DEGERLENDIRME.md` · Yol haritası: `YOL-HARITASI.md` · Değişiklikler: `DEGISIKLIK-GECMISI.md`

## 1. Proje kalemleri

| Kod | Konu | Durum | Kanıt (commit / CI / test) | Sıradaki adım |
|---|---|---|---|---|
| SNS-UI-001 | A1 Plus kurumsal tasarım | ✅ Tamamlandı ve yayında (11.12.2026; R05: yeni tasarım alternatifi istenmiyor) | Birleştirme `c264205`, yayın derlemesi `f4345dc`; Pages run 48848515966; axe run 48847183422 ve 48848522010 (119 sayfa × 2 görünüm, bulgu yok); davranış 130/130; önceki gün uyumu 12/12; SEO 122 sayfa aynı; kırık iç bağlantı 0; 54 araç birebir | Yayın sonrası LCP en çok 340 ms (yerel), canlı AR ilk ziyarette CLS 0,097 (yazı tipi yüklenmesi; <0,1); karanlık mod sonraki aşama |
| SNS-UI-008 | Yazı tiplerinin yerel barındırılması | ✅ Yayında (11.12.2026) | 5acd1bd, 4c593c8; Pages 48871107048; axe 48869845180; AR ilk ziyaret CLS ≤ 0,016 (lab, boş önbellek, 5+ ölçüm), canlı 0,015; görsel aynılık %0,00; Google isteği 0 | KVKK/gizlilik metninden Google Fonts maddesinin çıkarılması (onay bekliyor) |
| SNS-KV-001 | Gizlilik ve çerez açıklamaları (Google Fonts) | ✅ Yazı tipi düzeltmesi yayında (12.12.2026) · kapsamlı KVKK/tarayıcı depolama metni haftaya ertelendi | `48e6b3f`; 119 sayfada harici yazı tipi isteği 0; canlı kontrol | Haftaya: O-1…O-3 metinleri ve Metricool çerez araştırması |
| SNS-D011 | 2027 mevzuat geçişi | 🔄 Kısmen: envanter tamam (12.12.2026), O-4 yayında (12.12.2026); mimari haftaya · 19.12: yalnız YDO %27,83 ilan edilmiş, diğer 2027 değerleri yok | `3bd594e` envanter; `7e20431` deger-artis 2027 tahmini kaldırıldı; 19.12 envanterde P-08 satırı O-4 sonrasına göre düzeltildi | Haftaya: O-5 parametre deposu mimarisi; 2027 değerleri ilan edildikçe P kodlarıyla güncelleme |
| SNS-D008 | Libya ülke rehberi (TR) | ⏸ Ertelendi (haftaya) · taslak hazır, yayımlanmadı | Dal `taslak/libya-rehberi` `4e78f03` | Haftaya: Serdar Bey onayı → JSON-LD, harita bağlantısı, yayın |
| SNS-UI-006 | Mobil ve dil denetimi | ✅ Denetim ve düzeltmeler yayında (12.12.2026) · Farsça unvan haftaya | Denetim 12.12; düzeltmeler `7e20431` (gündem 768 px, 360 px e-posta ve kartlar, Altıoklar 2008, EN/AR/FA telefon-WhatsApp, menüde Calculators/Hesaplama Merkezi); 100 kontrol taşma 0, JS hatası 0; axe 48962266257 | Haftaya: Farsça mesleki unvan; TR'de iki `tel:` biçimi (küçük) |
| SNS-D004 | SEO, AEO ve GEO denetimi | 🔄 Kısmen: denetim tamam, llms.txt FA tekrarı düzeltildi (12.12.2026) | `7e20431` (llms.txt FA 16 → 8 satır); SEO alanları 119 sayfada değişmedi | Haftaya: başlık/açıklama optimizasyonu, datePublished, sameAs ve sosyal profil kontrolü |
| SNS-R07-GS | R07 gün sonu düzeltmeleri (O-4, O-7, O-10, 360 px, llms.txt, telefon/WhatsApp, EN/AR/FA menü) | ✅ Yayında (12.12.2026) | `7e20431`; Pages 48963006297; axe 48962266257 (119 sayfa × 2 görünüm, temiz); 54 araç dökümü birebir; O-4 testi 8/8 (2025/2026 önceki sürümle aynı); gizlilik testi 0 hata; UI testleri 0 hata; kırık iç bağlantı 0; canlı Chrome kontrolü tamam; geri dönüş `yedek/2026-12-12-r07-gunsonu-oncesi` | — |
| SNS-UI-005 | Kur bandı güncelliği (hafta sonu/tatil, eski sekme, bot gecikmesi) | ✅ Yayında (19.12.2026) | `dec232b`; Pages 50478067665; bant testleri 15/15, kur_onceki 12/12, 54 araç birebir; canlı 116/116 sayfa 18.12.2026; geri dönüş `yedek/2026-12-19-ui005-oncesi` | 21–23.12'de yedek zamanlamaların çalıştığını gözle |
| SNS-UI-009 | Hakkımızda profil fotoğrafı kadrajı | 🕓 Orijinal yüksek çözünürlüklü fotoğraf bekleniyor | Sitedeki görsel 360×360, zaten sıkı kırpılmış; çalışma alanındaki kopyalar (600×600, 900×900) da aynı kırpım | Serdar Bey orijinali iletince önce/sonra onaya sunulacak |
| SNS-UI-001 / kur | Kur botu güncel HTML üretir | ✅ Yayında (11.12.2026) · ilk gerçek yeniden üretim 14.12'de denetlendi | `dd7cb63`; 14.12 ilk çalıştırma yalnız `kurlar.json` (derleme tarihi uyuşmazlığı, denetim durdurdu) → `029d751`; 15–18.12 bültenleri `bc7e674`, `6ec4585`, `0863b22`, `7e8228a` sayfa bandıyla | SNS-UI-005 ile yedek zamanlamalar eklendi |
| SNS-D007-28 | İthalat 2.0 adım 1: tutarlar URL'den kaldırıldı | ✅ Yayında (11.12.2026) | `32540c8`; gizlilik testi 28/28 (`araclar/aktarim_gizlilik_testi.js`); R-01…R-07 tamam; 54 araç birebir; axe run 48850673504; Pages run 48852197072 | Adım 2: açık mevzuat kalemleri (ChatGPT) |
| SNS-D003 / D007 | İthalat Maliyeti 2.0 planı | 🕓 (19.12: takip kalemleri ana sayımla ✅1 · 🟡7 · 🔎9 = 17) ChatGPT araştırması: beş ana dosya (KKDF, ithalat KDV'si, muhasebe/maliyet, gümrük vergileri ve kıymet, matematik/yazılım denetimi); R04 dört aşama işlendi, beşinci aşamada yalnız denetim notu | `ITHALAT-2.0-REVIZYON-PLANI.md` R04 (12.12.2026); D007-13…42: 28 kabul, 2 kapsam notuyla kabul, itiraz yok; regresyon taslağı a23e673: KKDF örnekleri 2/2, transfer 17/17, iptal 8/8, kur 8/8, finansman 26/26 (hepsi kesin değil / taslak); sayı ayrıştırıcı eşlik 48/48 · doğru sonuç 17/48 | 17 takip kaleminin kapanması (açık: 2011/16 güncel yürürlüğü, cumartesi yorumu, KKDF kurunda yayım/geçerlilik ve tatil, iptal sonrası usul, emtiada dört vergi, satıcı vade farkı); yeni vergi motoru denetim bitmeden canlıya alınmaz |
| SNS-D002 | Libya yazısı | ✅ Yayında (06.12.2026) | `34c7797` | Açık kalemler `LIBYA-ACIK-MADDELER-2026-12-06.md` |
| Öneri 1 | Libya ülke merkezi (`/uluslararasi-ticaret/libya/`) | 🔄 TR taslak hazır (SNS-D008), onay bekliyor | `ULKE-REHBERI-MIMARISI.md`, `kaynak/ulke/_sablon.json`, `kaynak/ulke/libya.json` | ChatGPT kaynak denetimi → içerik → TR önizleme → onay |
| Öneri 8 | Test trafiği ayrıştırması (ölçüm temizliği) | ✅ Uygulandı (05.12.2026) | `fff5498`; Metricool günlük sayfa görüntüleme 03–05.12: 1.416 / 3.141 / 2.430 → 06–09.12: 39 / 8 / 5 / 7 | 14.12 kontrolü: 10.12 (0) ve 11.12 (8/3/3) düzelmedi → "eksik veri" olarak işaretli |
| SNS-LI-001 | LinkedIn kişisel profil | 🕓 Kapanış: mobil göz kontrolü | Ayrıntı depoda değil (kişisel) | 04.01.2027 ölçüm |
| G-2026-01 | Libya LinkedIn duyurusu | ✅ Yayımlandı (07.12.2026) · 7 günlük ölçüm 14.12'de alındı | İstatistikler depo dışında, özel takip dosyasında | 06.01.2027 (30 gün) ölçümü |

## 2. Analitik dönemi

- **Yeni analitik başlangıç dönemi: 07.12.2026.** Test trafiği filtresi 05.12.2026'da yayımlandı (`fff5498`); 06.12 geçiş günü sayılır.
- 07.12 öncesi veriler silinmez; yalnız dönem karşılaştırmalarında ve oran hesaplarında kullanılmaz (otomasyon ve yerel test ziyaretleri içerir).
- 14.12 kontrolü: Metricool'da 10.12.2026 sıfır ziyaret ve 11.12.2026 düşük veri düzelmedi; bu iki gün karşılaştırmalarda "eksik veri" sayılır.

## 3. Kur verisi ilkeleri (SNS-MASTER-R04 madde 2)

- Sitede gösterilen tarih **TCMB bülten tarihidir**; hafta sonu ve resmî tatilde son geçerli bülten kalır (bülten değişmezse bot dosya değiştirmez).
- Kur güncellemesi makale `dateModified`, sitemap `lastmod` ve canonical yapısını değiştirmez; bunlar içerik değişikliğine bağlıdır (denetim betiği zorunlu kılar).
- TCMB'ye ulaşılamazsa mevcut veri korunur; sayfa üretimi ya da denetim başarısızsa yalnız `kurlar.json` kaydedilir.
- Farklı kaynaklardan gelen kurlar TCMB verisi olarak gösterilmez; Libya resmî kuru ile paralel piyasa kuru ayrı tutulur (Döviz Merkezi ve ülke rehberi için de geçerli).

## 4. Bekleyen kararlar ve beklenen çalışmalar

**Serdar Bey:**
- Farsça H1 önerisi ("دفتر حسابداری رسمی" → "دفتر حسابدار رسمی"); karar verilene kadar değişmez.
- LinkedIn mobil göz kontrolü (SNS-LI-001 kapanışı).
- Libya yazısı için Search Console URL denetimi.
- Git geri dönüş etiketi: bu oturumdan etiket gönderilemiyor (vekil sunucu 403); geri dönüş noktası dal olarak tutuluyor (`yedek/2026-12-11-a1plus-oncesi` = `e9a06b4`). İstenirse elle etiket.

**ChatGPT:**
- İthalat 2.0 §10: 8 açık (🔎) ve 8 kısmen doğrulanmış (🟡) kalemin kaynaklı sonuçları.
- Libya birincil kaynak listesi; TCMB İhracat Genelgesi md. 8 (30.07.2026 sürümü) teyidi; PTS kayıt rehberi (23.11.2026); gözetim kuruluşu CoI duyurusu (31.08.2026).
- Ülke rehberi mimarisinin (`ULKE-REHBERI-MIMARISI.md`) denetimi.

## 5. Geri dönüş noktaları

| Dal | Commit | Anlamı |
|---|---|---|
| `yedek/2026-12-19-ui005-oncesi` | `7e8228a` | SNS-UI-005 kur bandı düzeltmesinden hemen önceki sürüm |
| `yedek/2026-12-12-r07-gunsonu-oncesi` | `c70bccb` | R07 gün sonu düzeltmelerinden hemen önceki sürüm |
| `yedek/2026-12-12-kv001-oncesi` | `ad514ee` | Gizlilik metni düzeltmesinden önceki sürüm |
| `yedek/2026-12-11-ui008-oncesi` | `6379814` | Yerel yazı tiplerinden hemen önceki sürüm |
| `yedek/2026-12-11-a1plus-oncesi` | `e9a06b4` | A1 Plus yayınından hemen önceki canlı sürüm |
| `yedek/2026-12-06-yayin-oncesi` | `01f5fa6` | R05 öncesi |
| `yedek/2026-12-06-ui001-oncesi` | `557be4b` | SNS-UI-001 başlangıcı öncesi |

## 6. SNS-MASTER-R08 kontrol noktası (12.12.2026 gün sonu)

Bugünkü son düzeltmelerden sonra yeni geliştirme başlatılmadı; çalışma haftaya kaldığı yerden devam eder.

### 6.1 Tamamlanan

| Tarih | İş | Kanıt |
|---|---|---|
| 11.12.2026 | SNS-UI-001 A1 Plus yayını; SNS-UI-008 yerel yazı tipleri; kur botu HTML; SNS-D007-28 tutarların URL'den kaldırılması | §1 tablosu |
| 12.12.2026 | SNS-D007-R04 bağımsız denetim aşamaları 1–5 plana ve regresyon taslağına işlendi (canlı motor değişmedi) | `ab9f60d`, `c8c78e1`, `dbff991`, `184d3c3`, `ad514ee`; regresyon dalı `a23e673` (66/66 taslak senaryo, sayı eşliği 48/48) |
| 12.12.2026 | SNS-KV-001 Google Fonts satırı (4 dil) | `48e6b3f` |
| 12.12.2026 | SNS-D011 envanteri (54 araç, 38 parametre) | `3bd594e` |
| 12.12.2026 | SNS-UI-006 ve SNS-D004 denetimleri; R07 toplu raporu ve 23 numaralı paket | `c70bccb` |
| 12.12.2026 | R07 gün sonu düzeltmeleri: O-4, O-7, O-10, 360 px taşmalar, llms.txt, EN/AR/FA telefon-WhatsApp, EN/AR/FA menüde Hesaplama Merkezi | `7e20431` |

### 6.2 Kısmen tamamlanan

| İş | Tamamlanan | Kalan |
|---|---|---|
| SNS-D011 2027 geçişi | Envanter (12.12), deger-artis tahmininin kaldırılması (12.12) | Parametre deposu mimarisi; 2027 değerleri ilan edildikçe güncelleme |
| SNS-D004 SEO | Denetim, llms.txt düzeltmesi (12.12) | Başlık/açıklama, datePublished, sameAs |
| SNS-KV-001 | Google Fonts düzeltmesi (12.12) | Kapsamlı KVKK ve tarayıcı depolama açıklamaları; Metricool çerez araştırması |
| SNS-UI-006 | Taşmalar, iletişim bağlantıları, menü, Altıoklar tarihi (12.12) | Farsça mesleki unvan; TR `tel:` biçim birliği |

### 6.3 Bekleyen (dış girdiye bağlı)

| İş | Beklenen | Tarih |
|---|---|---|
| İthalat Maliyeti 2.0 (SNS-D003/D007) | ChatGPT'nin beş ana araştırma dosyası ve toplu uygulama talimatı | ChatGPT'ye bağlı |
| Kur botu ilk gerçek HTML yeniden üretimi ve Metricool 10–11.12 verisi | ✅ Yapıldı (bkz. §1) | 14.12.2026 |
| LinkedIn G-2026-01 7 günlük ölçüm | ✅ Yapıldı (özel dosya) | 14.12.2026 |
| Apple İşletme konum incelemesi | ⚠ Tetiklendi ama oturum kapalıydı; sonuç bilinmiyor, Serdar Bey girişi gerekli | 16.12.2026 |
| LinkedIn profil ölçümü / G-2026-01 30 günlük ölçüm | Planlı kontrol | 04.01.2027 / 06.01.2027 |
| Libya yazısı Search Console URL denetimi; LinkedIn mobil göz kontrolü | Serdar Bey | — |

### 6.4 Ertelenen (haftaya, 12.12.2026 kararı)

İthalat Maliyeti 2.0 · `HM.sayi` · Libya ülke rehberi (SNS-D008) · kapsamlı KVKK ve tarayıcı depolama açıklamaları · Metricool çerez araştırması · 2027 parametre mimarisi · Farsça mesleki unvan · SEO başlık ve açıklama optimizasyonu · datePublished · sosyal medya profil bağlantılarının kapsamlı kontrolü · yeni özellikler ve tasarım değişiklikleri.

## 7. SNS-MASTER-R08 haftalık durum (19.12.2026)

Ayrıntı: `SNS-MASTER-R08-DURUM-RAPORU.md` (11 başlık). Özet:

| Kod | Durum | Son işlem |
|---|---|---|
| SNS-UI-005 | ✅ Yayında (`dec232b`) | 19.12.2026 |
| SNS-UI-009 | 🕓 Orijinal fotoğraf bekleniyor | 19.12.2026 |
| SNS-UI-001 / kur | ✅ 14–18.12 bültenleri işlendi | 18.12.2026 |
| SNS-D011 | 🔄 Yalnız YDO %27,83 ilan edilmiş; envanter belgesi düzeltildi | 19.12.2026 |
| SNS-D003 / D007 | 🕓 ChatGPT araştırması | 12.12.2026 |
| SNS-D008 | ⏸ Taslak, yayında değil | 12.12.2026 |
| SNS-KV-001 / SNS-D004 / SNS-UI-006 kalanları | ⏸ Ertelendi (O-1…O-3, O-5, O-14, O-15, Farsça unvan, TR `tel:`) | 12.12.2026 |
| G-2026-01 | 7 günlük ölçüm alındı | 14.12.2026 |
| Apple İşletme | ⚠ Oturum kapalı, sonuç bilinmiyor | 16.12.2026 |

Yeni riskler: duyuru akışı 10.12'den beri değişmedi (İSMMMO 1 kayıt), GitHub zamanlama gecikmesi (yedek zamanlama eklendi), Libya taslağındaki tarihlerin yaklaşması, Ocak 2027 parametre yoğunluğu, YouTube kullanıcı adının şahsi kanala çözülmesi.
