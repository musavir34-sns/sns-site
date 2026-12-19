# SNS-UI-010-R05 · Görsel prototip raporu

**Tarih:** 20.12.2026 · **Dal:** `taslak/ui010-signature-r05` (başlangıç `d93ca12`) · **Kapsam:** yalnız Türkçe ana sayfa ve Hesaplama Merkezi dizini · **Durum:** görsel onay bekliyor; canlıya alınmadı.

## 1. Nasıl çalışır
- `araclar/ui_signature_r05.py` + `kaynak/ui/sns-r05.css`; `ui_signature.uygula()` sonunda yalnız iki sayfada devreye girer.
- `PYTHONUTF8=1 python araclar/r05_derle.py` yalnız bu iki sayfayı üretir (R04 kontrol noktasındaki sayfalara katmanı uygular).
- Fotoğraf kayıtları: `GORSEL-LISANSLARI.md`.

## 2. Ne değişti
- **Tipografi:** R04 başlıklarının zayıflığının nedeni bulundu. Fraunces dosyası 100–900 ağırlık içeriyor, ama `@font-face` 300–500 ile sınırlıydı; kalın başlıklar yapay kalınlaştırılıyordu. Artık gerçek 700 kesimi kullanılıyor, yeni dosya indirilmiyor.
- **Giriş:** 45° kesimli krem/orman yeşili alan, siyah S kütlesi ve açık yeşil iç şerit. Logo aynı.
- **Taşınan metinler:** giriş paragrafı → "Uluslararası ticaret" alanı; oda/sicil satırı → Serdar Saraç bandı; mesai saatleri → açılır satır; dönen duyuru şeridi → SNS Gündem'in altı (HM'de dizinin altı).
- **SNS Gündem / Hizmetlerimiz / Finansal Dizin / Atlas / Analizler / Mesleki deneyim / İletişim** referans düzenine göre yeniden kuruldu.

## 3. Referanstan bilinçli farklar
- Üst menü ve kur bandı R04'teki gibi; menüler onaydan sonraki aşamada.
- Kategori açıklamaları sitedeki mevcut kısa metinler; referanstaki cümleler alınmadı.
- Gündem sütunlarında tanıtım cümlesi yerine gerçek duyuru, takvim ve yazılar var; bölüm bu yüzden referanstan uzun.
- Altı hizmet alanı korundu (referansta dört). Haritada hedef ülkeler bir ton koyu.
- Ana sayfadan çıkan küçük etiketler: "Güncel", "Hizmetler" Roma rakamları, "Hedef pazarlar", "Yazılar", yazı ve deneyim kategori etiketleri, "Kaynak: …" satırları (kurum adı sütun başlığında), HM tanıtım cümlesi.

## 4. Yapılan sınırlı denetim
- İki sayfada title, meta/link, JSON-LD, H1 ve bütün eski betikler R04 ile aynı. HM'ye yalnız "Tüm araçlar" betiği eklendi.
- 360, 390, 768, 800, 1024, 1100, 1280, 1440 ve 1920 px: yatay taşma yok, betik hatası yok.
- Arama, kategori, tüm araçlar, sık kullanılanlar, nefes molası, mesai, atlas vurgusu, telefon/WhatsApp: çalışıyor (1440 ve 390 px).
- axe (WCAG A/AA, iki sayfa × iki genişlik): 0 bulgu.

## 5. Yapılmayanlar
- Tam site derlemesi, 54 araç, regresyon ve performans ölçümü (talimat gereği onaydan sonra). R05 katmanı tam derlemede henüz denenmedi.
- Google haritası test tarayıcısında görüntülenemedi; çerçeve boşken adres ve "Google Haritalar'da aç" bağlantısı görünüyor.
