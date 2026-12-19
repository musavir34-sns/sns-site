# SNS-MASTER-R09 uygulama raporu

> Tarih: 19.12.2026 · Talimat: SNS-MASTER-R09 (ChatGPT 24 numaralı paketi kabul etti; açık bulgular saklı)
> Canlıya çıkan kod yok. A1 Plus tasarımı, logo, renk paleti, canlı hesap motorları, `HM.sayi` ve geri dönüş dalları değişmedi. Kod değişiklikleri ayrı dallarda.

## Özet tablo

| # | Madde | Sonuç | Yer |
|---|---|---|---|
| 1 | P-15 CSV, P-20 teyidi, 38 parametre testi | ✅ P-15 düzeltildi; P-20 resmî kaynakla teyit edildi; envanter testi 38/38, 0 hata | main `09c1b96`; dal `taslak/d011-parametre-deposu` |
| 2 | Parametre deposu prototipi | ✅ Ayrı dalda, canlıya bağlı değil; tahmin yasağı testle korunuyor | dal `taslak/d011-parametre-deposu` `9bcd5eb`; `PARAMETRE-DEPOSU-PROTOTIPI.md` |
| 3 | Duyuru botu araştırması | ✅ TÜRMOB güncel; İSMMMO eksik okunuyordu; düzeltme ayrı dalda | dal `taslak/duyuru-botu-ismmmo` `7071d32` |
| 4 | 21.12 analitik karşılaştırması | 🕓 Zamanlandı: 21.12.2026 15:17 | — |
| 5 | Libya yürürlük tarihleri | ✅ Yeniden kontrol edildi, değişiklik yok; yayımlanmadı | §5 |
| 6 | Metricool çerez araştırması ve KVKK hazırlığı | ✅ Araştırma tamam (0 çerez); metin taslakları onaya hazır | `KVKK-HAZIRLIK-R09.md` |
| 7 | SEO-GEO-DURUMU ve PROJE-DURUMU | ✅ Güncellendi; D001, D005, D006 ana tabloda | bu commit |
| 8 | İthalat 2.0 dalı ve motorun korunması | ✅ Dokunulmadı (`a23e673`, canlı motor aynı) | — |
| 9 | Kur botu 21–23.12 izlemesi | 🕓 Zamanlandı: 23.12.2026 21:47 | — |

## 1. SNS-D011 · P-15, P-20 ve envanter testi

- **P-15 hatası:** CSV satırı 9 sütundu. Sebep, `parametre_2026` alanına tırnaksız `;` girmesiydi (R08 belge düzeltmesinde benim eklediğim RG bilgisi). Alan tırnaklandı; test bu hatayı ilk çalıştırmada yakaladı.
- **P-20 teyidi:** 7582 sayılı Bazı Kanunlarda Değişiklik Yapılmasına Dair Kanun, RG 04.06.2026 / 33270 (GİB duyurusu). KVK 32/8'in yeni metnine göre sanayi sicil belgeli ve fiilen üretim yapan kurumların münhasıran üretim kazançları ile zirai üretim kazançlarına **%12,5** uygulanır. Bu oran 2027 ve izleyen dönem kazançlarına uygulanır; özel hesap döneminde 2027 takvim yılında başlayan dönemden itibaren geçerlidir. Eski 1 puan indirimi yeni metinde yok. Bu kazançlara 32/7 kapsamında ayrıca indirim uygulanmaz (PwC Vergi Bülteni 2026/35, değişiklik öncesi/sonrası tablosu).
  - Teyit edilmeyen: ihracat indiriminin 2027 oranı.
  - Bulgu: `kurumlar-vergisi` aracındaki "nitelikli üretim kazançlarına %12,5" ifadesi kanun lafzından farklı. Düzeltme önerisi onaya; canlı metne dokunulmadı.
- **Envanter testi** (`araclar/mevzuat_envanter_testi.py`):
  - **Yapı:** 8 sütun, P-01…P-38 tam ve sıralı, durum Y/S/T/A. Y satırlarında 2027 değeri boş olamaz. "İlan edilmedi" dışındaki her 2027 değeri resmî dayanak içermeli.
  - **MD ↔ CSV eşliği:** kodlar ve durumlar aynı.
  - **Site eşliği:** her kodun 2026 değeri, gösterilen kaynak dosyada bulunmalı. Toplam 112 kontrol, 38/38 kod.
  - **Tahmin yasağı:** `deger-artis` IST/TR'de 2027 anahtarı olmamalı.
  - **Sonuç:** 0 hata. Bozma denemeleri (asgari ücret, SGK tavanı, 2027 tahmini) testi düşürdü.
  - Testin kapsamı dışında: değerlerin mevzuata uygunluğu. Bu, dayanak sütunundaki resmî kaynaklarla ayrıca denetlenir.

## 2. Parametre deposu prototipi

- **İçerik:** 14 kod, 35 dönem kaydı. 2025 geçmişi korunur. 2027'de ilan edilmemiş dönemler `ilan_edilmedi` kaydıyla tutulur ve değerleri boştur. Tek 2027 yürürlük kaydı P-20u (%12,5, resmî).
- **Sorgu kuralı:** önceki yıla veya en yakın kayda düşülmez. Sorgu üç sonuçtan birini döndürür: `yururlukte`, `ilan_edilmedi` ya da `kayit_yok`.
- **Testler:**
  - 270 kontrol, 0 hata.
  - Python ile JS 150/150 sorguda aynı sonucu veriyor.
  - Tarife hesabı elle hesaplanan 5 örnekle birebir.
  - 2025/2026 değerleri 14 canlı aracın sabitleriyle birebir.
  - P-03'e 2027 için 42.939 TL tahmini girilince test 3 hatayla durdu.
- **Canlıya etkisi:** `sayfala.py` derleme farkı 0; hiçbir araç bu depoyu okumuyor.
- Ayrıntı ve sonraki adımlar: `PARAMETRE-DEPOSU-PROTOTIPI.md`.

## 3. Duyuru botu

| Kaynak | Bot ne okuyor | Kaynakta ne var (19.12, tarayıcı) | Sonuç |
|---|---|---|---|
| TÜRMOB `/Sirkuler` | 9 kayıt, en yeni 10.12.2026/137 | 9 sirküler, en yeni 10.12.2026/137 | ✅ Güncel. "Değişiklik yok" doğru: TÜRMOB 10.12'den beri yeni sirküler yayımlamamış |
| İSMMMO ana sayfa | 1 kayıt (10.12 e-defter duyurusu) | Ana sayfadaki dosya bağlantılarının çoğu yazısız görsel; botun başlık şartı (en az 15 karakter) bunları eliyor. Eğitim/üye dosyaları da kalıp dışında | ❌ Eksik |
| İSMMMO `/Yayin/2026-Mevzuat-Sirkulerleri--17144` | okunmuyor | 97 sirküler, en yeni **11.12.2026/97-1** | ❌ Bot bu listeyi hiç görmüyor |

**Düzeltme (dal `taslak/duyuru-botu-ismmmo`):**
- Ana sayfadaki "YYYY Mevzuat Sirkülerleri" bağlantısı bulunur (en yeni yıl seçilir; Ocak'ta 2027 sayfası açılınca kendiliğinden geçer). Oradaki sirküler listesi okunur ve ana sayfa duyurularıyla tarih sırasında birleştirilir.
- Sirküler sayfası okunamazsa eski davranışa düşülür ve uyarı yazılır.
- Kaynağın en yeni kaydı 21 günden eskiyse iş akışında uyarı çıkar.
- JSON yapısı ve site arayüzü değişmedi.
- Yerel test: TÜRMOB 137/136/135 sırası doğru; İSMMMO 12 kayıt, en yeni 97-1, mükerrer yok, yedek davranış ve yıl seçimi doğru; 0 hata.
- Not: İSMMMO başlıkları kaynakta büyük harfle yazılı ve öyle kalıyor (otomatik küçültme kısaltmaları bozabilir).

**İlgili mevzuat notu:** TÜRMOB 30.11.2026/131 ve İSMMMO 92-1 tecil faizindeki değişikliği bildiriyor. `vergi-borcu-taksit` aracındaki %18'in bu değişikliği yansıtıp yansıtmadığı doğrulanmalı (P-17, ayrı iş).

## 4. Analitik karşılaştırması (madde 4)

21.12.2026 15:17'de bu oturuma zamanlandı. Search Console ve Cloudflare için oturum gerekirse yalnız okunacak; oturum kapalıysa bildirilecek.

## 5. Libya yürürlük tarihleri (madde 5)

| Tarih (taslakta) | 19.12.2026 kontrolü | Kaynak |
|---|---|---|
| PTS geçiş dönemi 31.12.2026; eşikler 01.01.2027 (1 milyon USD / 750.000 USD) ve 31.03.2027 (100.000 USD) | Değişmedi; uzatma haberi yok. 10.12.2026 tarihli TAP haberi geçişin 31.12.2026'da bittiğini tekrar ediyor | Libya Herald (09.2026), Libya Economy Journal, TAP/Nessma (10.12.2026) |
| Karar 555/2026 paralel piyasa dövizi 02.11.2026–31.03.2027 | Değişmedi | Libya Herald (11.2026), bne IntelliNews |
| TCMB İhracat Genelgesi geçici md. 4: %35 satış 31.01.2027'ye kadar | Değişmedi; yeni uzatma yok | Basında 30.07.2026 yazısı ve süre uzatımı |

- Yeni gelişme: Libya Merkez Bankası yönetimi 29.11.2026'da resmî ve paralel kur arasındaki farkı daraltma önerilerini kabul etti. Birincil metin görülmedi; rehberin kur bölümünde ChatGPT denetiminde değerlendirilmeli.
- Rehber yayımlanmadı. 31.12.2026 geçtikten sonra "geçiş dönemi" ifadeleri geçmiş zamana çevrilmeli.

## 6. Metricool çerez araştırması ve KVKK (madde 6)

- **Sağlayıcı beyanı:** Metricool'un hukuki koşulları izleyicinin çerez, localStorage ve sessionStorage kullanmadığını yazıyor.
- **Canlı ölçüm:** 0 çerez; localStorage boş. sessionStorage'da yalnız sitenin kendi `sns-lg` anahtarı var.
- **Doğrulanamayan ifade:** "IP adresini saklamaz". Sağlayıcı metnine dayanan ifade önerildi.
- **Sitenin kendi tarayıcı depoları:** 5 anahtar ve Hesaplama Merkezi önbelleği envantere alındı.
- **Taslak metinler** (`KVKK-HAZIRLIK-R09.md`):
  - O-1: işlevsel depolama paragrafı;
  - O-2: GitHub Pages ve Microsoft Forms;
  - O-3: EN/AR/FA metinlerde tekil "ölçüm aracı" ifadesinin çoğula çevrilmesi;
  - O-4a: Metricool IP ifadesi.
- Yayındaki metinler değişmedi.

## 7. Belgeler (madde 7)

- `PROJE-DURUMU.md` R09 sürümüne getirildi:
  - "Son işlem" sütunu eklendi;
  - SNS-D001, SNS-D005, SNS-D006 ana tabloda (D006'nın tanımı kayıtlarda yok, teyit istendi);
  - eski/çelişkili kayıtlar düzeltildi: UI-008 "Google Fonts onay bekliyor" kaydı kapatıldı, İthalat 2.0 sayımı 9/7 yapıldı, tamamlanmış planlı kontroller çıkarıldı, karanlık mod notu kaldırıldı;
  - R08 bölümleri sürüm geçmişine özetlendi.
- `SEO-GEO-DURUMU.md`:
  - site haritası 119 adres;
  - eksikler O-14/O-15 ölçütleriyle güncellendi;
  - KVKK sayfasında H1 olmadığı yeniden doğrulandı;
  - ölçüm satırına çerez ölçümü ve eksik veri günleri eklendi.

## 8–9. Korunanlar ve izleme

- İthalat 2.0 regresyon dalı `a23e673` ve canlı motor değişmedi. ChatGPT'nin bağımsız mevzuat denetimi bekleniyor.
- Kur botu: 14–18.12 çalışmaları başarılı. 21–23.12 izlemesi 23.12.2026 21:47'de bu oturumda yapılacak; kontrol edilecekler mükerrer commit, denetim, Pages yayını ve yanlış uyarı.

## Onay bekleyenler

1. `taslak/d011-parametre-deposu` ve `taslak/duyuru-botu-ismmmo` dallarının birleştirilmesi.
2. KVKK metin taslakları (O-1, O-2, O-3, O-4a).
3. `kurumlar-vergisi` %12,5 ifadesinin kanun lafzına uyarlanması.
4. P-17 tecil faizi kontrolü (ayrı iş).
5. SNS-D006 tanımı.
