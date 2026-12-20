# SNS Danışmanlık sitesi — Claude Code çalışma notları

Statik site (GitHub Pages, snsdanismanlik.com.tr). Ana dala giden her commit **canlıya çıkar**.
Depo herkese açıktır: müşteri adı, şifre, anahtar, kişisel bilgi yazılmaz.

## Önce oku
1. `_belgeler/DEVAM.md` — nerede kalındı, sıradaki adım
2. `_belgeler/PROJE-DURUMU.md` — bütün kalemlerin durumu
3. `_belgeler/CALISMA-KURALLARI.md` — yedek, test, yayın, meslek kuralları

## Çalışma yöntemi (TVGO, Serdar Bey talimatı 20.12.2026)
- Rutin adımlarda (dal, derleme, test, hata düzeltme, belge) bağımsız ilerlenir; ara onay istenmez.
- Sonuç tek seferde sunulur: önizleme adresleri, ekran görüntüleri, test raporu.
- **Açık "yayınla" talimatı olmadan ana dala birleştirme ve canlı yayın yapılmaz.**
- `yedek/*`, `geri-donus/*` ve `taslak/*` dalları silinmez, üzerine zorla gönderim yapılmaz.
- Var olan çalışma sıfırdan kurulmaz; üstüne devam edilir.

## Değişmeyenler (ayrı onay gerekir)
- Logo SVG'si ve özgün geometrik ikonlar (`araclar/ui_signature_ikon.py`)
- Hesap motorları (`kaynak/hesap/`), `HM.sayi`, 2027 parametreleri, kur ve duyuru botları
- Yasal metinler, Libya rehberi, İthalat 2.0
- Telefon: 0538 515 44 54 — açık metin **ve** WhatsApp bağlantısı (SNS-ILETISIM-002). `taslak/iletisim-001b` birleştirilmez.

## Derleme
- Üretilen `index.html` dosyaları elle düzenlenmez; kaynak `kaynak/` altındadır.
- `PYTHONUTF8=1 python araclar/sayfala.py` (Windows'ta `PYTHONUTF8=1` gerekir).
- Signature görsel katmanı: `kaynak/ui/sns-signature.css` + `.js` + `araclar/ui_signature.py` (yalnız `taslak/ui010-*` dallarında).
- R05 katmanı (bütün sayfalar, dört dil): `araclar/ui_signature_r05.py` + `kaynak/ui/sns-r05-ortak.css` (menü, altbilgi, iç sayfalar) + `kaynak/ui/sns-r05.css` (ana sayfalar, dizin). Hızlı deneme: `PYTHONUTF8=1 python araclar/r05_derle.py [yol …]`; esas olan tam derlemedir.
- **Windows:** derleme `sitemap.xml` ve `llms.txt` satır sırasını, `_belgeler/HESAPLAMA-KAYNAKLARI.md` ile `SITE-ENVANTERI.md`
  yol ayırıcılarını değiştirir. İçerik aynıysa geri alın:
  `git checkout -- sitemap.xml llms.txt _belgeler/HESAPLAMA-KAYNAKLARI.md _belgeler/SITE-ENVANTERI.md`

## Yerel sunucu ve testler
İki sürüm ayrı portta: Signature 8765 (bu klasör), A1 Plus 8766 (`git worktree add --detach <klasör> origin/main`).
`python -m http.server 8765 --bind 127.0.0.1`

Test araçları depo dışına kurulur (`playwright@1.47.2`, `@axe-core/playwright@4.10.0`) ve `NODE_PATH` ile gösterilir.

| Test | Komut |
|---|---|
| Sayfa regresyonu | `PYTHONUTF8=1 python araclar/ui010_regresyon.py <a1_kök> .` |
| 54 araç dökümü | `node araclar/hesap_testleri.js <url>` — çalışılan klasördeki `_belgeler/HESAPLAMA-TESTLERI.md` dosyasını yazar; iki sürüm ayrı klasörde çalıştırılıp `diff` alınır |
| Etkileşim | `node araclar/ui010_etkilesim_testi.js <url>` |
| İletişim | `node araclar/iletisim_testi.js <url>` |
| axe (119 sayfa × 2) | `KOK=<url> node araclar/erisim_testi.js` |
| LCP/CLS | `node araclar/ui010_performans.js <a1_url> <r04_url>` — başka iş çalışmıyorken; gzip için iki sürümü `node araclar/ui010_sunucu.js <kök> <port>` ile sun |
| Ekranlar | `node araclar/ui010_ekran.js <url> <klasör>` |

## Commit
Türkçe mesaj, iş koduyla başlar (ör. `SNS-UI-010-R04: …`).
