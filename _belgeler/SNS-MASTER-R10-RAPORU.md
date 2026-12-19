# SNS-MASTER-R10 uygulama raporu

> Tarih: 19.12.2026 · Talimat: SNS-MASTER-R10 (ChatGPT 25 numaralı R09 paketini inceledi)
> Canlıya çıkan kod yok. Tüm kod değişiklikleri ayrı dallarda, onay bekliyor. A1 Plus tasarımı, renkler, logo, `HM.sayi`, canlı hesap motorları ve geri dönüş dalları değişmedi.

## Özet

| # | Madde | Sonuç | Yer |
|---|---|---|---|
| 1 | D011 parametre deposu | ✅ P-16 üç oran eklendi; 27 sınır günü testi; takvim ve Arapça/Farsça rakam doğrulaması; geçersiz matrah reddi; teyit durumu ayrıldı. **Birleştirilmedi** | `taslak/d011-parametre-deposu` `6065ec5` |
| 1b | Canlı gecikme zammı aracı | ⚠ Aynı üç dönem eksik → düşük hesap. Düzeltme hazır, **onay bekliyor** | `taslak/gecikme-zammi-oranlari` `e86a901` |
| 2 | Duyuru botu hata senaryoları | ✅ Önceki sirkülerler korunuyor; 19 senaryo kontrolü, 0 hata. **Yayından önce onaya** | `taslak/duyuru-botu-ismmmo` `d13c076` |
| 3 | P-17 tecil aracı | ✅ Denetlendi; %18 korunuyor; 7 metin önerisi; faiz formülü yaklaşık (gün esası teyit bekliyor) | `P17-TECIL-DENETIMI.md` |
| 4 | P-20 kurumlar vergisi metni | ✅ Kanuna uygun metin; formül değişmedi; 54 araç dökümü birebir | `taslak/kurumlar-vergisi-metin` `2690c6e` |
| 5 | KVKK | ✅ Dört dilde revize taslak; Metricool veri kategorileri sağlayıcı koşullarından; depolama anahtarları koddan | `KVKK-HAZIRLIK-R10.md` |
| 6 | SNS-D006 | ✅ "Navlun formüllerinin bağımsız denetimi" olarak kaydedildi; başlanmadı | `PROJE-DURUMU.md` |
| 7 | 21–23.12 kontrolleri | ✅ Zamanlamalar duruyor (21.12 15:17 analitik; 23.12 21:47 kur botu). Libya ve İthalat 2.0 onay bekliyor | — |

## 1. SNS-D011

- **P-16:** Eklenen oranlar:
  - 05.09.2018 %2 (62 sayılı CK);
  - 01.07.2019 %2,5 (1266 sayılı CK, RG 29.06.2019/30816);
  - 02.10.2019 %2 (1592 sayılı CK, RG 02.10.2019/30906).

  Kaynaklar: GİB gecikme zammı oran tablosu (arama özeti), Ulaştırma ve Altyapı Bakanlığı ile TÜRMOB tabloları. Sonraki kayıtlara karar numarası ve RG eklendi: 1947, 5801, 7782, 8484, 10556, 12028 (RG 27.11.2026/33443). On kaydın tamamı `resmi`.
- **Sınır testleri:** Her değişiklik için önceki gün, değişiklik günü ve sonraki gün sorgulanıyor. 9 değişiklik × 3 = 27 sorgu, Python ve JS aynı.
- **Tarih doğrulaması:**
  - Gerçek takvim kontrolü eklendi. Eski motor `2026-02-30`'u kabul ediyordu (kanıtlandı).
  - 13 geçersiz tarih ve `None`/`null`, 2026.5, `True` iki motorda da reddediliyor.
  - Arapça (٠-٩) ve Farsça (۰-۹) rakamlar iki motorda da önce ASCII'ye çevriliyor: `٢٠٢٦-١١-٢٧` → %3,2; `۲۰۲۶-۱۱-۲۶` → %3,7; `٢٠٢٦-٠٢-٣٠` reddediliyor.
- **Matrah:** Negatif, NaN, sonsuz, metin, `null` ve `true` iki motorda hata veriyor; 0 matrah 0. Eski motor −5 matrah için sessizce 0 dönüyordu (kanıtlandı).
- **Teyit durumu:** `arac_kaydi` → `teyit_bekliyor`. Sorgu sonucunda `teyit` alanı dönüyor; `resmi` kayıtta numaralı dayanak zorunlu. Özet: resmi 13, teyit_bekliyor 14 (liste test çıktısında).
- **Test:** 338 kontrol, 0 hata; Python/JS 150/150; envanter testi 0 hata. Ana dala birleştirilmedi.

## 1b. Canlı gecikme zammı aracı (önemli bulgu)

- **Sorun:** Araçtaki oran listesi 19.10.2010 %1,4'ten doğrudan 30.12.2019 %1,6'ya geçiyor. 05.09.2018–29.12.2019 arasında %2 / %2,5 / %2 yerine %1,4 uygulanıyor.
- **Etkisi (250.000 TL borçla):**

  | Dönem | Canlı araç | Doğru | Eksik |
  |---|---|---|---|
  | 05.09.2018–30.12.2019 | 55.416,67 TL | 82.958,33 TL | %33 |
  | 15.08.2018–15.01.2019 | 17.500 TL | 23.983,87 TL | — |
  | 31.03.2017–31.03.2020 | 127.516,13 TL | 155.008,06 TL | — |

  2019 Aralık sonrası vadeler etkilenmiyor.
- **Düzeltme** (`taslak/gecikme-zammi-oranlari`): oran listesine üç kayıt ve kaynak satırı eklendi. Formül değişmedi.
- **Test** (`gecikme_zammi_oran_testi.js`, gerçek sayfada):
  - 27 sınır günü, 5 çok aylık örnek (bağımsız hesapla), oran tablosu satır sayısı: 33 kontrol, 0 hata;
  - aynı test yayındaki sürümde 14 hata veriyor;
  - kur derleme denetimi geçti; axe 50498397855 başarılı.
- **Onay bekliyor.**

## 2. Duyuru botu

Senaryolar ve sonuçlar (`araclar/duyuru_botu_testi.py`, 19 kontrol, 0 hata):

| Senaryo | Beklenen | Sonuç |
|---|---|---|
| Normal | İSMMMO 12 kayıt, en yeni 11.12.2026/97-1 | ✅ |
| Sirküler sayfasında bağlantı hatası | Önceki sirkülerler korunur, uyarı yazılır | ✅ (R09 sürümünde 11 sirküler kayboluyordu, 1 kayıt kalıyordu) |
| Boş sayfa | Önceki sirkülerler korunur | ✅ |
| Yalnız bozuk tarihli kayıtlar (31.02, yanlış biçim, 32.13) | Önceki sirkülerler korunur | ✅ |
| Karışık bozuk ve geçerli kayıt | Bozuklar atlanır, geçerliler okunur | ✅ (R09 sürümünde bozuk tarih tüm okumayı düşürüyordu) |
| Ana sayfada bozuk tarihli duyuru; TÜRMOB'da bozuk tarih | Atlanır | ✅ |
| Ana sayfa okunamaz | İSMMMO kayıtları hiç değişmez | ✅ (uçtan uca) |
| Yıl bağlantısı yok | Önceki sirkülerler korunur | ✅ |
| Yıl geçişi: 2027 sayfası 2 kayıt | 2026 sayfası da okunur; 2027 en üstte | ✅ |
| Yıl geçişi: 2027 sayfası hata | 2026 kullanılır | ✅ |
| Mükerrer: aynı adres; aynı tarih + no farklı adres | Bir kez | ✅ |
| Önceki kayıtlarda bozuk girdi | Korunurken elenir | ✅ |
| Uçtan uca: sirküler dosyası yok | Önceki sirkülerler duyurular.json'da kalır | ✅ |

JSON yapısı ve site arayüzü değişmedi. **Yayın için onay bekleniyor.**

## 3. P-17 tecil

`P17-TECIL-DENETIMI.md`:
- **Uyumlu:** kapsam (30.11.2026), KDV 36 taksit, likidite eşikleri (48/60/72), defter tutmayan 60, ilk taksit Şubat 2027, %18, ihlal kuralı.
- **Eksik metin:** kapsam dışı borçlara bağlı ceza/faiz/zam/damga vergisi; KDV beyannamesi damga vergisi; her vergi dairesine ayrı başvuru; teminatta "aşan kısmın yarısı"; mevcut teciller; genel tecil faizi %29 notu.
- **Faiz formülü:** Araç ay esaslı ve tecilin Ocak 2027'de yapıldığını varsayıyor (bunu açıkça yazıyor). Tebliğ faizi tecil tarihinden her taksit ayının son gününe göre hesaplatıyor; gün esasının teyidi bekleniyor.
- **Sayısal kontrol:** Toplam faiz formülü taksit toplamıyla aynı (720.000 TL × 72 taksit → 394.200 TL).
- **Değişiklik yok.**

## 4. P-20 kurumlar vergisi

Taslak metin (yalnız açıklama ve kaynak satırı):
- Araç 2026 kurallarıyla hesaplar.
- 7582 sayılı Kanun md. 8 ile değişen KVK 32/8'e göre, 2027 ve izleyen dönemlerde (özel hesap döneminde 2027'de başlayan dönemden itibaren, md. 14/c) %12,5 uygulanır. Bu oran sanayi sicil belgesine sahip ve fiilen üretim yapan kurumların münhasıran üretim kazançlarına ve zirai üretim kazançlarına uygulanır.
- Bu kazançlara 32/7 ihracat indirimi ayrıca uygulanmaz.
- 2027 hesabı henüz araçta yok.

Formül değişmedi: 54 araç dökümü ana dal ile birebir (2.410 satır, fark 0). axe çalıştırması tetiklendi.

## 5. KVKK

`KVKK-HAZIRLIK-R10.md`:
- **Metricool (sağlayıcı koşulları):**
  - işlenen veriler: IP, sayfa adresi, varsa yönlendiren, pencere boyutu;
  - amaçlar: toplam sayım, yaklaşık ülke/bölge, aynı gün mükerrer sayımı önleme;
  - **IP en çok 36 saat tanımlanabilir tutulur**, sonra silinir veya geri döndürülemez biçimde anonimleştirilir;
  - alt işleyenler: AWS EMEA (Lüksemburg), STR (İspanya).
- **Canlı istek:** parametreler `hash`, `u`, `bw`, `bh`, `ref`; çerez 0.
- **Yayındaki hata:** "IP adresini saklamaz" ifadesi yanlış; taslakta kaldırıldı.
- **Depolama anahtarları (koddan):**
  - `hm-aktar`: okununca silinir, 10 dakika geçerli;
  - `sns-lg`: oturum boyunca;
  - `kur-kapat`: öneriyi 30 gün gizler, değer silinene kadar kalır;
  - `sns-ihracat-belge-v1`: kullanıcı silene kadar; kişisel veri içerebilir (imza yetkilisi, alıcı bilgileri, imza görseli);
  - `sns-sayma`: yalnız büro cihazları;
  - Service Worker önbelleği: sürüm değişince silinir.
- **Taslak metinler:** TR, EN, AR ve FA olarak hazır. AR/FA için dil denetimi önerilir.
- **Hukuki değerlendirmeye bırakılanlar:** yurt dışına aktarım (KVKK md. 9) ve işleme şartı.

## Onay bekleyenler

1. `taslak/gecikme-zammi-oranlari` (canlı araçta düşük hesap; öncelikli).
2. `taslak/duyuru-botu-ismmmo` (senaryo sonuçları yukarıda).
3. `taslak/kurumlar-vergisi-metin`.
4. P-17 metin önerileri; tecil faizinin gün esaslı hesabı için ChatGPT teyidi.
5. KVKK dört dil taslağı ve hukuki değerlendirme.
6. İhracat belgeleri aracına "taslağı temizle" düğmesi önerisi (kod değişikliği).
