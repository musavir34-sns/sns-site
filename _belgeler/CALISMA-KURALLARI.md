# Çalışma kuralları

Amaç siteyi yeniden yapmak değil; çalışan yapıyı koruyarak sistematik biçimde geliştirmek.
Kurallar 05.12.2026'da Serdar Saraç tarafından belirlendi.

## 1. Çalışan özellikler korunur
- Değişiklik yalnızca istenen kısımda yapılır; çevresindeki yapı, adresler (URL) ve tasarım bozulmaz.
- Bir adres değişecekse eski adres yönlendirme sayfasıyla korunur (ör. `hesaplama-merkezi/likidite-orani/`).
- Kaynak dosyalar `kaynak/` altındadır; üretilen `index.html` dosyaları elle düzenlenmez.

## 2. Yedek
- Depo GitHub'da; her değişiklik Git geçmişinde saklanır ve geri alınabilir.
- **Büyük değişiklikten önce** (menü, ana yapı, derleme betiği, toplu içerik) o anki durumun yedek dalı açılır:
  `git push origin HEAD:refs/heads/yedek/AAAA-AA-GG-konu` (etiket gönderimi bu ortamda kapalı olduğu için dal kullanılır).
- Başlangıç yedeği: `yedek/2026-12-05` (proje belgelerinin eklendiği durum).
- Geri dönüş: ilgili commit `git revert <commit>` ile geri alınır (geçmiş silinmez).

## 3. Kayıt
- Her commit mesajı Türkçe ve ne değiştiğini söyler; mevzuata dayanan değişiklikte dayanak yazılır (ör. "RG 27.11.2026").
- Önemli değişiklikler [DEGISIKLIK-GECMISI.md](DEGISIKLIK-GECMISI.md)'ye eklenir.
- Yol haritasındaki madde tamamlandığında [YOL-HARITASI.md](YOL-HARITASI.md)'de işaretlenir.

## 4. Test (canlıya geçmeden önce)
1. `python3 araclar/sayfala.py` hatasız çalışmalı.
2. Yerel sunucu: depo kökünde `python3 -m http.server 8765` → değişen sayfalar tarayıcıda açılır.
3. Playwright ile masaüstü (1280 px) ve telefon (390 px) kontrolü: sayfa hatası (`pageerror`) yok, yatay taşma yok.
4. Hesaplama aracında en az bir örnek elle doğrulanır (formül, yuvarlama, sınır değerler, eksi/sıfır girişler).
5. Yayından sonra GitHub Actions: **Erisilebilirlik testi**, **pages build and deployment**, **IndexNow** yeşil bitmeli.

## 5. Yayın
- Serdar Bey'in onayı gereken işler: yeni yazı, Hakkımızda/kişisel bilgi, mevzuat yorumu içeren metin, yasal metinler (KVKK, çerez).
- Teknik düzeltme, hata giderme, erişilebilirlik ve performans iyileştirmeleri test edilip doğrudan yayına alınabilir; sonra bildirilir.
- "Yazılarımızı yayınla" talimatı: yazı sitede **ve** sosyal medya hesaplarında yayımlanır.

## 6. Hesaplama araçları ve mevzuat
- Her araçta "Nasıl hesaplanır", uyarılar ve kaynak listesi bulunur; dökümü [HESAPLAMA-KAYNAKLARI.md](HESAPLAMA-KAYNAKLARI.md).
- Oran ve tutarlar birincil kaynaktan doğrulanır: Resmî Gazete, GİB, SGK, ilgili kanun/tebliğ. İkincil kaynak (bülten, blog, başka yapay zekâ) tek başına yeterli değildir.
- Doğrulanamayan bilgi sitede yer almaz veya "doğrulanamadı" diye işaretlenir. Mevzuat atfı uydurulmaz.
- Yıllık güncellenen parametreler (tarife, asgari ücret, SGK tavanı, maktu tutarlar, Yİ-ÜFE) Ocak ve Temmuz kontrolünde gözden geçirilir.

## 7. Güvenlik
- Şifre, erişim anahtarı, API anahtarı, doğrulama kodu, TC kimlik no, banka bilgisi depoya ve belgelere **yazılmaz**.
- Sitede bilinçli olarak herkese açık olan değerler gizli bilgi değildir: Cloudflare Web Analytics site belirteci, IndexNow anahtar dosyası, Search Console/Bing/Yandex doğrulama dosyaları.
- Depo herkese açıktır; belgeye müşteri adı, sözleşme ve ticari sır yazılmaz.

## 8. Meslek kuralları (3568 sayılı Kanun, TÜRMOB Haksız Rekabet ve Reklam Yasağı Yönetmeliği)
- Üstünlük iddiası yok ("en iyi", "ilk", "lider" gibi doğrulanamayan nitelemeler kullanılmaz).
- Meslektaşlarla kıyaslama ve dolaylı kötüleme yok.
- Müşteri adı, müşteri yorumu, referans listesi yok; vaka analizleri isimsiz.
- Ücret, indirim, "ücretsiz danışmanlık" yok; ücretli reklam ve öne çıkarma yok.
- Unvan: "Serbest Muhasebeci Mali Müşavir".

## 9. Ziyaretçi verisi
- Çerez kullanılmaz; ölçüm çerezsiz (Cloudflare Web Analytics, Metricool). Çerez onayı gerektiren araç (ör. Google Analytics 4) eklenmeden önce KVKK değerlendirmesi yapılır ve Serdar Bey'e sunulur.
- Büro cihazlarının ziyaretleri `?sayma=1` ile sayımdan çıkarılır (`?sayma=0` geri alır).

## 10. Öneri değerlendirme (ChatGPT ↔ Claude)
1. ChatGPT önerisi Serdar Bey tarafından Claude'a iletilir.
2. Claude teknik değerlendirmeyi [ONERI-DEGERLENDIRME.md](ONERI-DEGERLENDIRME.md) biçiminde yapar: mevcut durum, uyumluluk, risk, iş yükü, karar önerisi ve gerekçe.
3. Çelişkide alternatifler gerekçeleriyle Serdar Bey'e sunulur; karar onundur.
4. Karar ve gerekçe karar defterine yazılır; uygulanacaksa yol haritasına girer.
