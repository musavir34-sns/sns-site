# SNS-MASTER-R11 uygulama raporu

> Tarih: 19.12.2026 · Talimat: SNS-MASTER-R11 (ChatGPT 26 numaralı R10 paketini inceledi)
> Canlıya çıkan kod yok. Tüm kod değişiklikleri ayrı dallarda ve onay bekliyor. A1 Plus tasarımı, renkler, logo, `HM.sayi`, diğer hesap motorları ve geri dönüş dalları değişmedi. Parametre deposu ana dala birleştirilmedi.

## Özet

| # | Madde | Sonuç | Yer |
|---|---|---|---|
| 1 | Gecikme zammı hesap yöntemi | ✅ Tahsilat Genel Tebliği Seri A No 1'e göre motor yazıldı: tam ay eski oranla, kesir günlük oranla bölünüyor, vade hariç, ödeme dahil. Resmî Örnek 9 birebir (20,28 TL). 51 kontrol, 0 hata. **Onay bekliyor** | `taslak/gecikme-zammi-oranlari` `2efdd12` |
| 1b | Canlı araç için geçici uyarı | ✅ Hazır. **Onay bekliyor** | `taslak/gecikme-zammi-uyari` `73ae02a` |
| 2 | Tecil faizi gün esaslı motor | ✅ Taksit × yıllık % × gün / 36.000; başvuru tarihi alanı eklendi; fiilî ödeme tarihi desteği var; %18 korunuyor. Resmî Seri A/1 Örnek 1 birebir (601,34 TL). 13 kontrol, 0 hata. **Onay bekliyor** | `taslak/tecil-faizi-gun-esasli` `e31cf84` |
| 3 | Libya 750.000 USD eşiği | ✅ Kaynak kaydedildi; yayındaki yazı ve adresi korunuyor | `LIBYA-ACIK-MADDELER-2026-12-06.md` |
| 4 | Duyuru botu yayın hazırlığı | ✅ Okunamayan yılın eski kayıtları korunuyor; kaynaklar resmî alan adlarıyla sınırlı; 29 kontrol, 0 hata; GitHub'da gerçek kaynaklardan deneme okuması yapıldı. **Yayın onayı bekliyor** | `taslak/duyuru-botu-ismmmo` `0c0d6bf` |
| 5 | Kurumlar vergisi metni | ✅ 2026 ile 2027 farkı ayrı bir kutuda öne çıkarıldı. **Yayın onayı bekliyor** | `taslak/kurumlar-vergisi-metin` `7a69b59` |
| 6 | KVKK | ✅ Yurt dışı aktarım dayanağı belgelendi; ihracat belgeleri aracına isteğe bağlı taslak saklama ve "tüm taslağı temizle" eklendi (13 kontrol, 0 hata) | `KVKK-YURTDISI-AKTARIM-R11.md`; `taslak/ihracat-belge-taslak` `12006ce` |
| 7 | SNS-SOSYAL-001 | ✅ Haftada iki paylaşım; üç taslak ve takvim pakette; Libya taslağına 750.000 USD eşiği eklendi. Zamanlama LinkedIn bağlantısı ve onay sonrası başlayacak | Paket: `SNS-SOSYAL-001-taslaklar.md` |

## 1. Gecikme zammı (Seri A No 1)

### 1.1 Uygulanan kurallar

Tebliğ metni mevzuat.net üzerinden okundu (GİB PDF'leri otomatik erişime kapalı).

- **Süre:** Vade günü hariç, ödeme günü dahil.
- **Tam ay:** Her aylık dönem, dönemin başladığı gün yürürlükte olan oranla hesaplanır. Dönem içinde oran değişse de o dönemin tamamına eski oran uygulanır.
- **Kesir:** Ay kesri gün esasıyla hesaplanır. Günlük oran = aylık oran / 30; altı haneye **yukarı** yuvarlanır (örneğin %3,7 → 0,001234).
  - Kesir içinde oran değişirse, değişiklik gününden itibaren yeni günlük oran uygulanır.
  - 30 günlük kesir tam ay sayılır.
- Yayındaki araç ay içinde ağırlıklı ortalama kullanıyordu ve günlük oranı yuvarlamıyordu. Bu iki fark da giderildi.
- Gecikme faizi ve pişmanlık zammı hesapları değişmedi.

### 1.2 Resmî örnek

| Örnek | Veri | Tebliğ sonucu | Yeni motor |
|---|---|---|---|
| Örnek 9 | 120 TL; vade 26.12.2004; ödeme 15.05.2005; oran %4 → %3 (02.03.2005) | 4 + 4 + 4 + 3 = 18,00 TL (aylar) + 19 gün × 0,001 × 120 = 2,28 TL → **20,28 TL** | **20,28 TL**; aylık oranlar [4, 4, 4, 3]; kesir 19 gün / 2,28 TL |

### 1.3 Test (`araclar/gecikme_zammi_oran_testi.js`, 51 kontrol, 0 hata)

- Örnek 9 sonucu.
- Günlük oran yuvarlama değerleri.
- 27 sınır günü.
- Ay içinde oran değişimi:
  - 21.11–20.12 dönemi 3.700 TL;
  - 27.11'de başlayan dönem 3.200 TL;
  - 15.06.2019 → 15.07.2019 dönemi 2.000 TL.
- 30 günlük kesir (7.400 TL).
- Çok aylı hesabın bağımsız hesapla karşılaştırılması.
- Tablonun 10 satırı.

### 1.4 54 araç dökümü

Yeni sürüm ile ana dal arasında yalnız gecikme zammı bölümü farklı; diğer araçlar birebir aynı. Örnek senaryo 100.000 TL, 26.09.2025 → 15.12.2026:

| | Yayındaki araç | Yeni motor |
|---|---|---|
| Gecikme zammı | 55.107,85 TL | 55.427,30 TL |
| 26.09–26.11.2025 | 1 ay %4,5 + 1 ay "%4,165 karma" | 2 ay %4,5 (dönem başındaki oran) |
| 19 günlük kesir | %3,226 | %3,201 (günlük oranlar toplamı) |

### 1.5 Geçici uyarı

`taslak/gecikme-zammi-uyari` dalı yalnız bir uyarı paragrafı ekliyor. Paragraf hesap kartının üstünde yer alıyor ve `role="note"` taşıyor. Motoru değiştirmiyor.

Bu dal iki durumda kullanılabilir:
- düzeltme onaylanana kadar hemen yayına alınabilir;
- ya da düzeltme doğrudan onaylanırsa hiç kullanılmaz.

axe 50500623601 başarılı.

## 2. Tecil faizi (gün esaslı)

### 2.1 Motor

- **Faiz formülü:** Her taksit için taksit tutarı × yıllık oran × gün / 36.000. Gün sayısı başvuru tarihinden (dahil) ödeme tarihine (dahil) kadar sayılır; sonuç kuruşa yuvarlanır.
- **Taksit vadesi:** Plan ayının son günü.
- **Taksit tutarı:** Lira kesirleri ilk taksite eklenir (B/21 md. 7).
- **Erken ödeme:** Fiilî ödeme tarihine kadar faiz.
- **Oran segmentleri:** Oran düştüğünde değişiklik gününden itibaren yeni oran uygulanır. Oran arttığında eski oran korunur (Seri A/1).
- **Başvuru tarihi alanı:** 03.12.2026–05.02.2027 aralığıyla sınırlı.
- **Oran:** %18 değiştirilmedi.

### 2.2 Testler (`araclar/tecil_faizi_testi.js`, 13 kontrol, 0 hata)

- **Seri A/1 Örnek 1:** 10.000 TL, 5 taksit, %24 → 40,00 / 78,67 / 122,67 / 158,67 / 201,33 TL; toplam **601,34 TL**. Birebir.
- **B/21 planı:**
  - 1. taksit 28.02.2027, 76 gün, 380 TL;
  - 12. taksit 31.01.2028, 413 gün.
- **Taksit bölme:**
  - 300.000 / 36 → 8.345 + 8.333;
  - 1.000,55 / 3 → 334,55 + 333.
- **Erken ödeme:** 31.01.2027 → 48 gün, 240 TL.
- **Oran düşüşü:** %29 → %18 segmentli hesap 340,28 TL.
- Arayüz satırı, ilk taksit ve %18 varsayılan oranı.

### 2.3 54 araç dökümü

Yalnız vergi borcu taksit bölümü farklı. Örnek: 1.000.000 TL, başvuru 15.12.2026.

| | Yayındaki (ay esaslı) | Yeni (gün esaslı) |
|---|---|---|
| Toplam tecil faizi | 403.500,00 TL | 432.775,49 TL |
| 1. taksit (28.02.2027, 76 gün) | 20.300,00 TL | 20.812,94 TL |

Yayındaki araç ilk taksitte 1 ay faiz hesaplıyor. Kanunî hesapta başvurudan vadeye kadar geçen 76 gün sayılıyor. Bu nedenle yayındaki araç faizi düşük gösteriyor.

### 2.4 Mevcut tecillerde oran değişikliği (B/21 md. 10–11) — ayrı değerlendirme

- **Md. 10:** Mevcut teciller devam eder. Tebliğin yayımından sonra vadesi gelen taksitlere %18, önceki taksitlere eski oranlar uygulanır.
- **Md. 11:** Bekleyen başvurularda tebliğ yayımına kadar eski oranlar, sonrasında %18 uygulanır.

Araç yeni tecil başvurusu içindir. Mevcut tecil senaryosu araca eklenmedi; yalnız açıklama metninde belirtiliyor.

axe 50500799641 başarılı.

## 3. Libya 750.000 USD eşiği

- **Kaynak:** Ticaret Bakanlığı Trablus Ticaret Müşavirliği, 29.10.2026, https://dtybs.ticaret.gov.tr/blog/post/35849/
- **Doğrulama:** ChatGPT doğruladı. Claude'un otomatik erişiminde adres yazı dizinine açıldı ve yazı içeriği görülemedi. Bu durum kayıtta belirtildi.
- Yayındaki yazı ve adresi korunuyor.
- SOSYAL-001 Libya taslağına eşik eklendi.

## 4. Duyuru botu

- **Yıl bazında koruma:** Bir yıl sayfası okunamazsa o yılın önceki kayıtları korunuyor. Okunan yılların kayıtları güncelleniyor.
- **Kaynak sınırı:** Yalnız `https` ile `turmob.org.tr` ve `ismmmo.org.tr` alan adları (ve alt alan adları) kabul ediliyor. Göreli ve `//` ile başlayan adresler tamamlanıyor.
- **Test:** `araclar/duyuru_botu_testi.py`, 29 kontrol, 0 hata. Yerel test verileri `araclar/test-verileri/` altında.
- **GitHub deneme okuması** (dalda workflow_dispatch, çalıştırma 50502325419 ve 50502453000): TÜRMOB 9 kayıt, İSMMMO sirküler 97, İSMMMO duyuru 12 kayıt okundu.
  - Dalın kendisine yazma adımı beklendiği gibi çakıştı ve hiçbir şey gönderilmedi. Ana dalda bu adım normal çalışır.
- **Yayın sonrası:** İlk zamanlı çalışmanın sonucu kontrol edilecek.

## 5. Kurumlar vergisi

- R10 metni (32/8 notu ve kaynak satırı) korunuyor.
- Hesap kartının üstüne "2026 ve 2027 hesapları farklıdır" kutusu eklendi.
- Formül değişmedi; 54 araç dökümü ana dalla aynı.
- axe sonucu aşağıdaki tabloda.

## 6. KVKK

- **Yurt dışı aktarım:** `KVKK-YURTDISI-AKTARIM-R11.md` hazırlandı. İçeriği:
  - 6698 s. K. md. 9 (7499 s. K. ile değişik) ve Yönetmelik (RG 10.07.2024/32598);
  - hizmet tablosu: Metricool, Cloudflare, GitHub Pages;
  - A–D seçenekleri ve taslak paragraf.

  Yeterlilik kararı yok. Standart sözleşme seçilirse Kurum'a 5 iş günü içinde bildirim gerekir. Arızi aktarım sürekli aktarım için kullanılamaz. Hangi dayanağın seçileceği Serdar Bey'in ve ChatGPT hukuki denetiminin kararıdır.
- **IP saklama süresi:** 36 saat (ChatGPT teyidi) taslaklarda kullanılıyor.
- **İhracat belgeleri aracı:**
  - "Taslağı bu cihazda sakla" kutusu varsayılan olarak kapalı; daha önce saklanmış taslak varsa açık geliyor. Kutu kapalıyken hiçbir şey saklanmıyor; kutu kapatılınca saklanan taslak siliniyor.
  - "Tüm taslağı temizle" iki adımlı çalışıyor ve tarayıcı penceresi açmıyor.
  - 13 kontrol, 0 hata. 54 araç dökümünde yalnız bu araç farklı (aşağıda).

## 7. SNS-SOSYAL-001

- Haftada iki paylaşım (salı ve perşembe önerisi) takvimde.
- Üç taslak:
  - Libya PTS (750.000 USD eşiğiyle);
  - %18 tecil;
  - 2027 parametreleri.

  Açıklanmamış rakam içermiyor.
- Duyuru botu notu R11'e göre güncellendi.
- Metricool'da LinkedIn hâlâ bağlı değil. Zamanlama, bağlantı kurulduktan ve Serdar Bey onay verdikten sonra başlayacak.

## 8. Test ve erişilebilirlik özeti

| Dal | Commit | Test | axe |
|---|---|---|---|
| taslak/gecikme-zammi-oranlari | `2efdd12` | 51/0 | 50500548620 ✅ |
| taslak/gecikme-zammi-uyari | `73ae02a` | — | 50500623601 ✅ |
| taslak/tecil-faizi-gun-esasli | `e31cf84` | 13/0 | 50500799641 ✅ |
| taslak/duyuru-botu-ismmmo | `0c0d6bf` | 29/0 | (HTML değişmedi) |
| taslak/kurumlar-vergisi-metin | `7a69b59` | döküm birebir | 50502595704 ✅ |
| taslak/ihracat-belge-taslak | `12006ce` | 13/0 | 50502748132 ✅ |
| taslak/d011-parametre-deposu | `6065ec5` | 338/0 | (birleştirilmeyecek) |

Ana dal: `76a9153` (KVKK yurt dışı + Libya kaynak). Derleme farkı 0; kur derleme denetimi geçti.

## 9. Onaya sunulanlar

1. Gecikme zammı düzeltmesi (`2efdd12`). İki seçenek var:
   - doğrudan yayın;
   - ya da önce geçici uyarı (`73ae02a`), sonra düzeltme.
2. Duyuru botu yayını (`0c0d6bf`).
3. Kurumlar vergisi metni (`7a69b59`).
4. Tecil faizi gün esaslı motor (`e31cf84`). R11 talimatına göre formül ve testler ChatGPT onayından sonra yayımlanacak.
5. İhracat belgeleri taslak saklama (`12006ce`).
6. KVKK: yurt dışı aktarım dayanağı seçimi ve dört dil metnin yayını.
7. SOSYAL-001: üç taslak ve takvim.

## 10. Bekleyen

- **Türkiye–BAE ÇVÖA yazısı:** ChatGPT metni bekleniyor. Mevzuat ön kontrolü başladı (anlaşma RG 27.12.1994/22154, yürürlük 26.12.1994, uygulama 01.01.1995; md. 10 temettü %5/%10/%12; değişiklik protokolü aramada bulunmadı, GİB listesinden teyit edilecek; GVK mük. 20/D şartları 7582 s. K. ve 333 Seri No.lu Tebliğ).
- **Zamanlı kontroller:** 21.12 analitik karşılaştırması; 23.12 kur botu izlemesi.
- **D003/D007, D005, D006, D008:** ChatGPT denetimi bekleniyor.
