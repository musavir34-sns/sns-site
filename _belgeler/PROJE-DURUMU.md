# SNS ana proje durum tablosu

> Son güncelleme: 12.12.2026 · Ana takip sürümü: **SNS-MASTER-R07** (12.12.2026) · Toplu denetim: `SNS-MASTER-R07-DENETIM-RAPORU.md`
> Bu dosya herkese açık depodadır: müşteri adı, özel LinkedIn istatistikleri, erişim bilgisi ve kişisel bilgi içermez.
> Ayrıntılı karar kaydı: `ONERI-DEGERLENDIRME.md` · Yol haritası: `YOL-HARITASI.md` · Değişiklikler: `DEGISIKLIK-GECMISI.md`

## 1. Proje kalemleri

| Kod | Konu | Durum | Kanıt (commit / CI / test) | Sıradaki adım |
|---|---|---|---|---|
| SNS-UI-001 | A1 Plus kurumsal tasarım | ✅ Tamamlandı ve yayında (11.12.2026; R05: yeni tasarım alternatifi istenmiyor) | Birleştirme `c264205`, yayın derlemesi `f4345dc`; Pages run 48848515966; axe run 48847183422 ve 48848522010 (119 sayfa × 2 görünüm, bulgu yok); davranış 130/130; önceki gün uyumu 12/12; SEO 122 sayfa aynı; kırık iç bağlantı 0; 54 araç birebir | Yayın sonrası LCP en çok 340 ms (yerel), canlı AR ilk ziyarette CLS 0,097 (yazı tipi yüklenmesi; <0,1); karanlık mod sonraki aşama |
| SNS-UI-008 | Yazı tiplerinin yerel barındırılması | ✅ Yayında (11.12.2026) | 5acd1bd, 4c593c8; Pages 48871107048; axe 48869845180; AR ilk ziyaret CLS ≤ 0,016 (lab, boş önbellek, 5+ ölçüm), canlı 0,015; görsel aynılık %0,00; Google isteği 0 | KVKK/gizlilik metninden Google Fonts maddesinin çıkarılması (onay bekliyor) |
| SNS-KV-001 | Gizlilik ve çerez açıklamaları (Google Fonts) | ✅ Yazı tipi düzeltmesi yayında (12.12.2026); diğer öneriler onayda | `48e6b3f`; 119 sayfada harici yazı tipi isteği 0; canlı Chrome kontrolü; geri dönüş `yedek/2026-12-12-kv001-oncesi` | O-1…O-3 (işlevsel yerel depolama, Microsoft Forms ve barındırma, EN çoğul) Serdar Bey onayı |
| SNS-D011 | 2027 mevzuat geçişi | 🔄 Envanter tamam, uygulama yok | `3bd594e`; `MEVZUAT-2027-GECIS.md`, `mevzuat-2027-parametre-envanteri.csv` (54 araç, 38 parametre) | O-4 deger-artis 2027 tahmininin kaldırılması, O-5 mimari; 2027 değerleri ilan edildikçe P kodlarıyla güncelleme |
| SNS-D008 | Libya ülke rehberi (TR) | 🕓 Taslak hazır, onay bekliyor (yayımlanmadı) | Dal `taslak/libya-rehberi` `4e78f03`; kırık bağlantı 0; 390/1440 taşma yok | O-6 Serdar Bey onayı → JSON-LD ve harita bağlantısıyla yayın; EN/AR ayrı denetim |
| SNS-UI-006 | Mobil ve dil denetimi | ✅ Denetim tamam; düzeltmeler onayda | 100 kontrol: sayfa taşması 0, JS hatası 0; 3 öğe taşması; ekran görüntüleri R07 paketinde | O-7…O-12 (gündem 768 px, e-posta 360 px, deneyim kartları 360 px, Altıoklar tarihi, telefon bağlantıları, EN/AR/FA araç erişimi) |
| SNS-D004 | SEO, AEO ve GEO denetimi | ✅ Denetim tamam; değişiklik yok | 119 sayfa: canonical ve JSON-LD hatası 0; robots tümüne açık; GitHub Pages doğrudan | O-13…O-15 (llms.txt FA tekrarı, datePublished ve uzun başlıklar, sameAs birliği) |
| SNS-UI-001 / kur | Kur botu güncel HTML üretir | ✅ Yayında (11.12.2026) | `dd7cb63`; `araclar/kur_derleme_denetimi.py`; elle çalıştırma run 48849425406 ("Yeni bülten yok" yolu) | İlk gerçek yeniden üretim 14.12.2026 bülteninde kontrol edilecek |
| SNS-D007-28 | İthalat 2.0 adım 1: tutarlar URL'den kaldırıldı | ✅ Yayında (11.12.2026) | `32540c8`; gizlilik testi 28/28 (`araclar/aktarim_gizlilik_testi.js`); R-01…R-07 tamam; 54 araç birebir; axe run 48850673504; Pages run 48852197072 | Adım 2: açık mevzuat kalemleri (ChatGPT) |
| SNS-D003 / D007 | İthalat Maliyeti 2.0 planı | 🕓 ChatGPT araştırması: beş ana dosya (KKDF, ithalat KDV'si, muhasebe/maliyet, gümrük vergileri ve kıymet, matematik/yazılım denetimi); R04 dört aşama işlendi, beşinci aşamada yalnız denetim notu | `ITHALAT-2.0-REVIZYON-PLANI.md` R04 (12.12.2026); D007-13…42: 28 kabul, 2 kapsam notuyla kabul, itiraz yok; regresyon taslağı a23e673: KKDF örnekleri 2/2, transfer 17/17, iptal 8/8, kur 8/8, finansman 26/26 (hepsi kesin değil / taslak); sayı ayrıştırıcı eşlik 48/48 · doğru sonuç 17/48 | 17 takip kaleminin kapanması (açık: 2011/16 güncel yürürlüğü, cumartesi yorumu, KKDF kurunda yayım/geçerlilik ve tatil, iptal sonrası usul, emtiada dört vergi, satıcı vade farkı); yeni vergi motoru denetim bitmeden canlıya alınmaz |
| SNS-D002 | Libya yazısı | ✅ Yayında (06.12.2026) | `34c7797` | Açık kalemler `LIBYA-ACIK-MADDELER-2026-12-06.md` |
| Öneri 1 | Libya ülke merkezi (`/uluslararasi-ticaret/libya/`) | 🔄 TR taslak hazır (SNS-D008), onay bekliyor | `ULKE-REHBERI-MIMARISI.md`, `kaynak/ulke/_sablon.json`, `kaynak/ulke/libya.json` | ChatGPT kaynak denetimi → içerik → TR önizleme → onay |
| Öneri 8 | Test trafiği ayrıştırması (ölçüm temizliği) | ✅ Uygulandı (05.12.2026) | `fff5498`; Metricool günlük sayfa görüntüleme 03–05.12: 1.416 / 3.141 / 2.430 → 06–09.12: 39 / 8 / 5 / 7 | 10.12 sıfır ve 11.12 eksik veri 14.12 raporunda yeniden kontrol |
| SNS-LI-001 | LinkedIn kişisel profil | 🕓 Kapanış: mobil göz kontrolü | Ayrıntı depoda değil (kişisel) | 04.01.2027 ölçüm |
| G-2026-01 | Libya LinkedIn duyurusu | ✅ Yayımlandı (07.12.2026) | İstatistikler depo dışında, özel takip dosyasında | 14.12 (7 gün) ve 06.01.2027 (30 gün) ölçümleri |

## 2. Analitik dönemi

- **Yeni analitik başlangıç dönemi: 07.12.2026.** Test trafiği filtresi 05.12.2026'da yayımlandı (`fff5498`); 06.12 geçiş günü sayılır.
- 07.12 öncesi veriler silinmez; yalnız dönem karşılaştırmalarında ve oran hesaplarında kullanılmaz (otomasyon ve yerel test ziyaretleri içerir).
- Açık kontrol: Metricool'da 10.12.2026 sıfır ziyaret ve 11.12.2026 eksik veri; 14.12 raporunda yeniden çekilecek.

## 3. Kur verisi ilkeleri (SNS-MASTER-R04 madde 2)

- Sitede gösterilen tarih **TCMB bülten tarihidir**; hafta sonu ve resmî tatilde son geçerli bülten kalır (bülten değişmezse bot dosya değiştirmez).
- Kur güncellemesi makale `dateModified`, sitemap `lastmod` ve canonical yapısını değiştirmez; bunlar içerik değişikliğine bağlıdır (denetim betiği zorunlu kılar).
- TCMB'ye ulaşılamazsa mevcut veri korunur; sayfa üretimi ya da denetim başarısızsa yalnız `kurlar.json` kaydedilir.
- Farklı kaynaklardan gelen kurlar TCMB verisi olarak gösterilmez; Libya resmî kuru ile paralel piyasa kuru ayrı tutulur (Döviz Merkezi ve ülke rehberi için de geçerli).

## 4. Bekleyen kararlar ve beklenen çalışmalar

**Serdar Bey:**
- KVKK ve çerezler sayfası ile EN/AR/FA gizlilik sayfalarından "Google Fonts" maddesinin çıkarılması (yasal metin).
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
| `yedek/2026-12-11-ui008-oncesi` | `6379814` | Yerel yazı tiplerinden hemen önceki sürüm |
| `yedek/2026-12-11-a1plus-oncesi` | `e9a06b4` | A1 Plus yayınından hemen önceki canlı sürüm |
| `yedek/2026-12-06-yayin-oncesi` | `01f5fa6` | R05 öncesi |
| `yedek/2026-12-06-ui001-oncesi` | `557be4b` | SNS-UI-001 başlangıcı öncesi |
