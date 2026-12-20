# SNS-YZ-2027-DUBAI — iki yazı, taslak raporu (20.12.2026)

Dal: `taslak/yazi-2027-hazirlik-dubai` (temel: `origin/main` 7d8d312, R05 yayında). Serdar Bey'in "yayınla" talimatıyla (20.12.2026 12:02) yayına alındı; geri dönüş dalı `yedek/2026-12-20-yz-2027-dubai-oncesi`.

## Eklenenler
| Adres | Kaynak dosya | Liste etiketi |
|---|---|---|
| `/yazilar/2027-mali-hazirlik-yil-sonu-kontrol-listesi/` | `kaynak/yazilar/2027-mali-hazirlik-yil-sonu-kontrol-listesi.html` | Gündem |
| `/yazilar/dubai-turkiye-ticaret-ve-vergilendirme/` | `kaynak/yazilar/dubai-turkiye-ticaret-ve-vergilendirme.html` | Ticaret |

- `kaynak/tek-sayfa.html`: iki yazı `#yazilar-sayfa` listesinin başına eklendi (mevcut yazı silinmedi).
- `araclar/sayfala.py` → `YAZI_ARAC`: yazı 1 → yeniden değerleme, kurumlar vergisi, nakit akış; yazı 2 → çifte vergilendirme anlaşmaları, yurt dışı ödeme stopajı, uluslararası proje kârlılığı. Hesap motorlarına dokunulmadı.
- Derlemeyle güncellenenler: yazı sayfaları, `/yazilar/`, SNS Gündem bandı (bütün sayfalar), site haritası, `llms.txt`, Article JSON-LD (yazar Serdar Saraç, tarih 2026-12-20), ilgili araç sayfalarındaki "ilgili yazılar".
- Görsel eklenmedi: lisansı belgelenmiş uygun görsel yok. Ana sayfadaki R05 yazı alanı yalnız fotoğraflı üç kartı gösterdiği için yeni yazılar orada kart olarak çıkmaz; SNS Gündem bandında ilk sırada ve `/yazilar/` listesinin başında görünür.

## ChatGPT metnine göre yapılan değişiklikler
**Yazı 1**
- Kategori "Gündem · Vergi ve finans yönetimi" → "Gündem · Yıl sonu" (sitedeki iki parçalı biçim).
- TÜRMOB bağlantısı (`/Slider/Detay/c0e4b960-…`) doğrulanan duyuru adresiyle değiştirildi: `turmob.org.tr/haberler/a7cf4021-…` (14.12.2026).
- İç bağlantılar: yıl sonu yeniden değerleme yazısı ve aracı, yazarkasadan e-Arşiv yazısı, kur farkı, kurumlar vergisi, nakit akış ve işletme sermayesi araçları. Sitede ayrı bir "vergi takvimi" sayfası bulunmadığından bu bağlantı eklenmedi.
- 2027'ye ait kesinleşmemiş tutar yazılmadı (metin zaten "kesin tutar gibi kullanmayın" diyor).

**Yazı 2**
- Dayanak maddeleri metne eklendi: KDV Kanunu md. 9 (sorumlu sıfatıyla KDV), KVK md. 30 (stopaj), md. 33 (yabancı vergi mahsubu), md. 13 (transfer fiyatlandırması); kaynak 5 "md. 3, 7, 13, 30 ve 33" oldu.
- Anlaşma kaynağına TBMM onay kanunu metni eklendi; 23'üncü maddedeki mahsup yöntemi bu metinden doğrulandı.
- "Free Zone" → "serbest bölge (Free Zone)", "Federal Tax Authority" → "BAE Federal Vergi İdaresi (FTA)"; birkaç cümlede küçük dil düzeltmesi.
- İç bağlantılar: hizmet ihracatında %100 kazanç indirimi, ihracatta vergisel avantajlar, LED ekranın yurt dışında kurulumu, yabancıların Türkiye'de şirket kurması yazıları; `/uluslararasi-ticaret/`; çifte vergilendirme, stopaj, Incoterms ve proje kârlılığı araçları.
- Liste etiketi "Uluslararası" yerine "Ticaret": 92 px'lik etiket sütununa sığmıyor; yazı sayfasındaki kategori satırı "Uluslararası · Dış ticaret · Vergi" olarak kaldı.

## Mevzuat kontrolü
Doğrulandı: 599 s. VUK GT (RG 24.11.2026/33440, %27,83); VUK geçici 37 (7571 s.K. md. 34, RG 25.12.2025; 2025–2027); 589 s. VUK GT (basit usul ve işletme hesabında e-Arşiv tutar sınırı 1.1.2027'de kalkıyor); 598 s. VUK GT (YN ÖKC, taksi mali cihazı, mobil ödeme); KVK 32/C (7524 s.K.); KEOA yürürlüğü 1.9.2023; BAE kurumlar vergisi %0/%9, 375.000 AED, nitelikli serbest bölge %0/%9; TÜRMOB 14.12.2026 duyurusu (2027 hadleri tahmini); TR–BAE ÇVÖA md. 23 mahsup yöntemi (TBMM metni).

Açık kalan:
- Yayın öncesi (20.12.2026) iki yazıdaki 18 dış kaynak bağlantısı tarayıcıda tek tek açıldı; hepsi yanıt verdi ve doğru belgeye gidiyor. Paketteki `kars.gib.gov.tr/mevzuat/kanun/435` adresi Kars Defterdarlığı sayfasına gidip içerik göstermediği için KVK bağlantısı `mevzuat.gov.tr/MevzuatMetin/1.5.5520.htm` ile değiştirildi. FTA SSS sayfaları geç yükleniyor; içerik (%0/%9, 375.000 AED, %5 VAT, nitelikli serbest bölge şartları) sayfada doğrulandı.
- ÇVÖA md. 4, 5 ve 7 numaraları anlaşmanın standart yapısına uygun; metinden ayrıca okunmadı. (md. 12 ve 23, GİB özelgesinde de geçiyor.)
- Önceki bekleyen SNS-YZ-BAE (Türkiye–BAE ÇVÖA yazısı) ile konu örtüşüyor; o yazı gelirse bu yazıya bağlanmalı.

## Testler
| Test | Sonuç |
|---|---|
| Derleme | Hatasız; 122 sayfa |
| Sayfa regresyonu (ana dal ↔ taslak) | Beklenen farklar: 2 yeni sayfa, site haritası ve `llms.txt`. SNS Gündem bandı 12 öğe gösterdiği için en eski iki yazı (yeniden değerleme yazıları) banttan çıktı; ikisi de listede, site haritasında ve yazı 1'in içinden bağlı. Başka fark yok. |
| İç bağlantı ve çapa (iki yazı) | Kırık yok |
| JSON-LD | Geçerli Article; canonical ve meta açıklama doğru |
| 54 araç dökümü | Ana dal ile aynı (diff boş) |
| axe WCAG 2.2 AA (ana sayfa, `/yazilar/`, `/gundem/`, iki yazı, iki araç × masaüstü/mobil) | Bulgu yok |
| Mobil yatay taşma | Yok; yazı 2'deki üç sütunlu tablo mobilde kendi içinde kayıyor |
