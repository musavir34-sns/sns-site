# Devam belgesi

> Son güncelleme: 20.12.2026. Her oturum sonunda güncellenir. Komutlar: `CLAUDE.md`.

## Nerede kalındı
- **İş:** SNS-UI-010-R05 (SNS Signature tasarımı) **20.12.2026'da yayına alındı**; dört dil, bütün site.
- **Yayın commit'i:** `5c34feb`. **Geri dönüş dalı:** `yedek/2026-12-20-r05-oncesi` (`19aa258`, A1 Plus).
- **Canlı doğrulama:** 133 adres test edilen sürümle aynı; 10 sayfa × 2 görünüm tarayıcıda hatasız. Ayrıntı: `SNS-UI-010-R05-RAPORU.md`.
- **Geri alma:** ana dalda `git revert -m 1 5c34feb`. Kur botu sonradan sayfa ürettiyse `index.html` çakışmaları `sayfala.py` ile yeniden üretilerek çözülür; güncel `kurlar.json` ve `duyurular.json` korunur.

## Sıradaki adımlar
0. SNS-UI-011 (22.12.2026 yayında): 2027 asgari ücret haberi resmî düzenlemeler çıktıkça güncellenecek (`kaynak/yazilar/2027-asgari-ucret-aciklandi.html`, META `guncelleme` ve `onemli.son_kontrol`). Yeni önemli gelişme eklemek için yazı META'sına `onemli` alanı yeterli (bkz. `SNS-UI-011-RAPORU.md`).
0. SNS-YZ-2027-DUBAI (20.12.2026 yayında): 2027 defter tutma hadleri ve asgari ücret resmi olarak açıklanınca `kaynak/yazilar/2027-mali-hazirlik-yil-sonu-kontrol-listesi.html` 8. madde güncellenir. Rapor: `SNS-YZ-2027-DUBAI-RAPORU.md`.
1. 21–23.12: kur botunun ilk R05 çalışması izlenir (yayın öncesi denemede denetimi geçti); `kur_derleme_denetimi.py` uyarısı olmamalı.
2. Saha hızı (LCP/CLS) izlenir; yerel ölçümde mobil çoğu sayfada A1 Plus'tan 0,2–0,5 sn yavaş, hedef içinde.

## Serdar Bey'in kararını bekleyenler
- EN/AR/FA sayfalarında numara görünür metin olarak da yazılsın mı? (Şu an canlıda da yalnız WhatsApp bağlantısı.)
