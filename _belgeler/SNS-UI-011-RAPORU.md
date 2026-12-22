# SNS-UI-011 — Önemli Gelişmeler (22.12.2026)

Talimat: Serdar Bey, 22.12.2026 21:43 (uygulama ve koşullu yayın onayı) ve 21:49 · 22:04 (yayın onayı: Resmî Gazete/SGK düzenlemeleri beklenmeden, açıklamayı aktaran kaynaklarla ve ön hesaplama işaretiyle yayımla).
Dal: `taslak/ui011-onemli-gelismeler` · geri dönüş: `yedek/2026-12-22-ui011-oncesi`.

## Yayın sistemi
- Kaynak: önemli gelişme, `kaynak/yazilar/<slug>.html` META'sına eklenen `onemli` alanıyla tanımlanır:
  `kategori`, `yayin`, `yururluk`, `one_cikan_gun` (varsayılan 7), `son_dakika` + `dogrulama` (ikisi birlikte yoksa "Son dakika" yazılmaz), `son_dakika_saat` (varsayılan 48), `son_kontrol`, `rakamlar` ([değer, etiket]).
- Güncelleme tarihi META `guncelleme` alanıdır; haberin başında "Yayın · Son güncelleme · Yürürlük" olarak görünür.
- Ana sayfa: giriş görselinden sonra, SNS Gündem'in üstünde en yeni önemli gelişme (`#onemli`). Süre derlemede ve tarayıcıda (`data-bitis`) kontrol edilir; süresi dolan haber ana sayfadan kalkar, arşivde kalır.
- Arşiv: `/onemli-gelismeler/` (`kaynak/sayfalar/onemli-gelismeler.html`, `<!--ONEMLI-->` yer tutucusu).
- Gündem: "Önemli Gelişmeler" filtresi (`#gundem-onemli`), "Önemli gelişme" rozeti; kurum duyuruları (TÜRMOB/İSMMMO) ayrı türde kalır. Menü › Gündem'e "Önemli gelişmeler" eklendi.
- Yapılandırılmış veri: `NewsArticle` (`datePublished`, `dateModified`, `articleSection`).
- EN/AR/FA sayfalarına dokunulmadı; otomatik çeviri yok.
- Değişen dosyalar: `araclar/sayfala.py`, `kaynak/tek-sayfa.html` (yazı listesi, gündem filtresi/betiği, menü, rozet stili), yeni `kaynak/sayfalar/onemli-gelismeler.html`, yeni `kaynak/yazilar/2027-asgari-ucret-aciklandi.html`. Hesap motorları, logo, R05 CSS dosyaları, kur/duyuru botları değişmedi.

## İlk haber: 2027 asgari ücret
- Resmî teyit: ÇSGB asgari ücret sayfası ve PDF tablosu (01.01.2027–31.12.2027): brüt 42.966,00 · net 36.521,10 · işveren maliyeti 51.022,13 (imalat, 5 puan) / 52.311,11 (2 puan) / 53.170,43 (indirimsiz). Kontrol: 22.12.2026 21:50.
- Basında geçen 42.965,42 / 42.965,88 brüt rakamları kullanılmadı; resmî tablo 42.966,00.
- Açıklamayı aktaran kaynaklar: Bloomberg HT, Gazete Oksijen (aylık 2.270 TL asgari ücret desteği yalnız bu açıklamaya dayanır; maliyete katılmadı).
- Ön hesaplama olarak işaretlenenler: GSS %6 (CB Kararı 10602), Bağ-Kur %35,75/%30,75, isteğe bağlı %33, borçlanma %45/%32 (7566 s.K.), PEK tavanı 9 kat, işsizlik ödeneği %40 / üst sınır %80, staj %30 (3308 geçici 12; 7599 s.K. ile süre uzatıldı), OKS %3 (kuruş atılır), kıdem örnekleri.
- Kıdem tazminatı tavanı: asgari ücrete bağlı değil; 2027 tavanı açıklanmadı, rakam verilmedi (2026/2: 73.729,87).
- İşsizlik ödeneğindeki 17.186,40 TL örnek olarak sunuldu, yasal alt sınır değildir.
- İmalattaki 5 puanın 2027'de sürmesi Cumhurbaşkanı kararına bağlı; metinde belirtildi.
- Sitede işveren maliyeti ve SGK borçlanma için ayrı araç yok; mevcut araçlara (net–brüt, kıdem-ihbar, işsizlik maaşı) bağlantı verildi. Araçların 2027 yıl geçişi ayrı çalışmadır.

## İzleme (yayından sonra)
Asgari Ücret Tespit Komisyonu kararı (Resmî Gazete), SGK 2027 genelgeleri, asgari ücret desteği düzenlemesi, imalat 5 puan uzatma kararı, Ocak 2027 kıdem tazminatı tavanı. Yayımlandığında aynı sayfa güncellenir, `guncelleme` ve `son_kontrol` değişir.

## Testler (yerel, 22.12.2026)
| Test | Sonuç |
|---|---|
| Derleme | Hatasız, 124 sayfa |
| Regresyon (ana dal ↔ taslak) | Beklenen farklar: 2 yeni sayfa, site haritası, llms.txt, menü betiğinde yeni bağlantı, Gündem bandında yeni haber (en eski yazı banttan çıktı) |
| 54 araç dökümü | Ana dalla aynı |
| İletişim | 897 kontrol, 0 hata |
| Etkileşim | 422 kontrol, 0 hata |
| axe WCAG 2.2 AA | Tam tarama: 123 sayfa × 2 görünüm, 0 bulgu |
| 390 / 1440 px | Yatay taşma yok |
