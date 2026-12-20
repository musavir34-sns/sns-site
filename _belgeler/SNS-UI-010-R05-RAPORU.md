# SNS-UI-010-R05 · Son revizyon, tam uygulama ve test raporu

**Tarih:** 20.12.2026 · **Dal:** `taslak/ui010-signature-r05` · **Durum:** onaylandı ve **20.12.2026'da yayına alındı** (`5c34feb`). İlk prototip: `SNS-UI-010-R05-PROTOTIP-RAPORU.md`.

## 1. İstenen yedi düzenleme
| # | İstek | Yapılan |
|---|---|---|
| 1 | Hesaplama Merkezi ikonları | Masaüstünde 60 → 71 px (%18); hücre yüksekliği ve iç boşluklar azaltıldı |
| 2 | Üst menü | Logo aynı. Kalın serif büro adı, iki satırlı düzen (üstte rehberler ve diller, altta menü), çerçevesiz 15,5 px yazı, bulunulan bölümde yeşil alt çizgi, dolu yeşil İletişim. Bağlantılar aynı |
| 3 | Mobilde kapanan alanlar | WhatsApp düğmesi 1400 px altında üst çubukta durur; daha geniş ekranda içerik sütununun dışındaki boşlukta sabittir. "SNS Hesap" bildirimi artık sabit değil, dizinin altında akış içindedir |
| 4 | Mobil SNS Gündem | Her kurumdan en yeni kayıt, iki takvim satırı, iki yazı; dönen şerit mobil ana sayfada gizli. "Tümü" bağlantıları duruyor |
| 5 | Mobil altbilgi | Künye etiket/değer satırları; yasal ve sosyal bağlantılar düzenli ızgara. Hiçbir bilgi silinmedi |
| 6 | Harita | Gerçek Chrome'da açıldığı doğrulandı. Google'a ulaşılamazsa çerçeve gizlenir, adres ve "Google Haritalar'da aç" bağlantısı görünür |
| 7 | Fotoğraf lisansları | Üçü de CC0; kanıt ve arşiv bağlantıları `GORSEL-LISANSLARI.md` içinde |

## 2. Tasarım sisteminin uygulanması
- **Kapsam:** 119 sayfa, dört dil. Ortak katman `kaynak/ui/sns-r05-ortak.css`; ana sayfalar ve dizin `kaynak/ui/sns-r05.css`; üretim `araclar/ui_signature_r05.py`.
- **EN/AR/FA ana sayfaları** Türkçe ana sayfanın bileşenleriyle kuruldu. Sağdan sola düzende giriş geometrisi 180° döner; S harfi ters dönmez. Yeni eklenen metin yalnız "Read / WhatsApp / Office details" karşılıklarıdır; yazı açıklamaları yazıların kendi meta açıklamalarından alınır.
- **Mega menüler:** solda orman yeşili tanıtım paneli, sağda ince çizgili sütunlar; Hesaplama Merkezi menüsünde R05 ikonları.
- **İç sayfalar, yazılar, bülten, gündem ve araçlar:** gerçek kalın serif başlık, beyaz kart yerine ince çizgi, köşeli düğme, orman yeşili sonuç alanı, araç sayfasında kategori ikonu.
- Her sayfaya yalnız o sayfada kullanılan bileşenlerin stili yazılır.

## 3. Bilinçli kararlar
- Arapça/Farsça yazı tipi dosyası en çok 600 ağırlık içerir; yapay kalınlaştırma yapılmadı.
- Ana sayfalardan çıkan metinler yalnız küçük etiketlerdir (Roma rakamları, "Hedef pazarlar", "Güncel", "Kaynak: …" gibi). İç sayfalarda metin, bağlantı ve kimlik kaybı yok.
- `iletisim_testi.js` ve `ui010_etkilesim_testi.js` yeni kararlara göre güncellendi; eski R04 seçicileri kaldırıldı, mobil çakışma, harita yedeği ve menü denetimleri eklendi. `ui010_regresyon.py` dizindeki tek yeni betiğe ("Tüm araçlar") izin verir; eski betikler birebir aranır.

## 4. Test sonuçları
| Test | Sonuç |
|---|---|
| Sayfa regresyonu (120 sayfa, A1 Plus ile) | 952 kontrol, 0 hata |
| 54 araç dökümü (A1 Plus ile karşılaştırma) | fark 0 |
| Etkileşim (320–1920 px, dört dil) | 422 kontrol, 0 hata |
| İletişim (16 sayfa × 3 görünüm) | 897 kontrol, 0 hata |
| axe WCAG 2.2 A/AA (119 sayfa × 2 görünüm) | 0 bulgu |
| Harita | Gerçek Chrome'da açık; engellenince yedek adres ve bağlantı çalışıyor |

**Yerel performans** (ortanca, 5 tekrar; mobil 1,6 Mbps ve 4 kat yavaş işlemci; saha verisi değildir):

| Sayfa (mobil) | LCP A1 Plus | LCP R05 | CLS R05 |
|---|---|---|---|
| TR ana sayfa | 1,36 sn | 1,31 sn | 0,000 |
| EN | 1,08 | 1,48 | 0,000 |
| AR | 1,27 | 1,73 | 0,000 |
| FA | 1,21 | 1,71 | 0,000 |
| Hesaplama Merkezi | 0,99 | 1,18 | 0,001 |
| İthalat maliyeti aracı* | 1,23 | 1,57 | 0,000 |
| Yazı* | 1,17 | 1,61 | 0,000 |

Masaüstünde LCP en çok 0,33 sn, CLS en çok 0,010*. Hedefler (2,5 sn / 0,1) aşılmadı; R05 mobilde çoğu sayfada canlı sürümden 0,2–0,5 sn yavaştır. Mobil sayfa ağırlığı EN dışında 55–95 KB fazladır.
\* İlk tam ölçümden. Ardından yalnız mobil üst çubukta menü düğmesinin yeri ayrıldı (kayma 0,094 → 0,000) ve ilk beş sayfa yeniden ölçüldü.

Test sırasında bulunup düzeltilenler: bej kutularda düşük kontrast (49 sayfa), mobil alt menünün üst satırları örtmesi, bölüm başlıklarının açık menünün üstüne çıkması, 1366 px'te WhatsApp düğmesinin bağlantılara değmesi. 54 araç dökümü renk ve üst çubuk düzeltmelerinden önce alındı; sonrasında araç betiklerinin birebir aynı olduğu regresyonla yeniden doğrulandı.

## 5. Değişmeyenler
Logo, hesap motorları, `HM.sayi`, mevzuat metinleri ve parametreler, `kurlar.json`, kur/duyuru botları, `sitemap.xml`, `robots.txt`, `llms.txt`, title/meta/JSON-LD/H1.

## 6. Yayın (20.12.2026)
- **Yayın commit'i:** `5c34feb`; geri dönüş: `yedek/2026-12-20-r05-oncesi` (`19aa258`).
- **Yayın öncesi kontrol:** AR/FA girişindeki marka geometrisi 180° döndürülmüş (aynalanmamış) "S"; harita bağlantısı aynı anda tek yerde; kredi örneği (100.000 TL, 12 ay, %2,49) bağımsız hesapla aynı: taksit 10.188,86 TL, toplam 122.841,36 TL, yıllık maliyet %48,23. Bölüm 4'teki işlev testleri bu düzeltmeden sonra yinelendi; performans yinelenmedi.
- **Kur botu denemesi:** sahte yeni bültenle 116 sayfada yalnız kur/gündem bandı değişti, denetim geçti.
- **Canlı doğrulama:** 119 sayfa + 14 veri/görsel dosyası 200 ve test edilen içerikle aynı; 10 sayfa × 2 görünümde betik hatası, kırık dosya ve yatay taşma yok; harita açık; WhatsApp numarası doğru.
- **GitHub iş akışları:** Pages ve IndexNow başarılı; erişilebilirlik testi başarılı.
