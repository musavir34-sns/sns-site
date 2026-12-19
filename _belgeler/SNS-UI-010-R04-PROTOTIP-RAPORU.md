# SNS-UI-010-R04 · SNS Signature bütünleşik prototip

> Tarih: 20.12.2026 · Talimat: `00-SNS-UI-010-R04-SON-TALIMAT.md` (R03 teknik şartları yürürlükte) + Serdar Bey'in çalışma yöntemi kararı (20.12.2026 00:05)
> Dal: `taslak/ui010-signature-r04` (R03 dalı `taslak/ui010-signature-r03` üzerinden sürdürüldü; R03 commit'leri korunuyor)
> **Yayın onayı değildir.** Canlı site ve ana dal A1 Plus ile devam ediyor. Serdar Bey açıkça "yayınla" demeden birleştirme ve yayın yapılmaz.

## 1. Çalışma yöntemi (20.12.2026 kararı)

- R04 kararları kesin kabul edildi.
- Rutin tasarım adımları ayrı dalda toplu ilerletildi; ara onay istenmedi.
- Prototip tek seferde sunuluyor; yayın onayı en sonda isteniyor.
- Değiştirilmeyenler:
  - yasal içerikler, hesap motorları ve `HM.sayi`;
  - 2027 parametreleri, kur ve duyuru botları;
  - Libya rehberi, İthalat 2.0;
  - canlı site.

## 2. R04'te yapılanlar (R03 prototipinin üstüne)

**Ana sayfa (TR) — birleşik masaüstü/mobil görsellerdeki sıra ve ritim**

| Sıra | R04 bölümü | Uygulama (gerçek içerik) |
|---|---|---|
| 1 | Kur bandı | Mevcut TCMB bandı, tarih, önceki iş günü, durdurma düğmesi (iş mantığı aynı) |
| 2 | Logo, menü, rehberler, dil | Orijinal logo SVG'si, gerçek menüler ve mega menüler, rehber bağlantıları, TR/EN/AR/FA |
| 3 | C-Geometri giriş | Orman yeşili zemin; kalın Fraunces H1 (aynı metin). "Serdar Saraç, SMMM" ve tam unvan. Hizmetler sayfasının ilk dört grubu tek satırda (Müşavirlik · Vergi & Denetim · Finans Yönetimi · Dış Ticaret). Mevcut açıklama. Altı çizili bağlantılar: Hizmetler, Hesaplama Merkezi, İletişim bilgileri, WhatsApp. "Mesleki deneyim" kısa bağlantıları. Sağda krem diyagonal üzerinde siyah-yeşil dolu S soyutlaması; tek seferlik ≤1,02 sn hareket, reduced-motion'da hareket yok |
| 4 | SNS Gündem | Mevcut TÜRMOB/İSMMMO duyuruları (bot verisi), vergi takvimi ve mesai saatleri. Kutusuz, dikey çizgilerle ayrılan yayın sütunları |
| 5 | Hizmetler | Altı grubun tamamı ve bütün alt hizmetler. Keskin ayırıcılı tipografik dizin (masaüstü 3, mobil 2, 360 px'de 1 sütun) |
| 6 | Finansal Dizin | **Yeni bölüm.** Orman yeşili panel, gerçek araç araması (54 araç + 12 pratik kayıt), Tüm araçlar, Sık kullanılanlar. 9 gerçek kategori, gerçek açıklama ve araç sayısıyla 3×3 düz dizin. Mobilde panel tam genişlik, 390 px'de 2 sütun, 360 px'de 1 sütun |
| 7 | SNS Atlas | Natural Earth 1:50m gerçek sınırlar. Türkiye orman yeşili; dokuz hedef pazar hafif yeşil dolgu ve ince orman yeşili kontur. Liste ve rehber bağlantısı (Libya) ile "ofis/şube/temsilcilik değildir" notu korunuyor |
| 8 | Analizler ve görüşler | Gerçek üç yazı. Fotoğraf yerine **açıkça temsili** geometrik işaretler (kategori ikonları); uydurma ofis/proje fotoğrafı yok |
| 9 | Serdar Saraç, SMMM bandı | **Yeni bant.** Unvan, oda ve sicil, hakkımızdaki doğrulanmış cümle, "Mesleki deneyim →". Ardından mevcut Hakkımızda, Mesleki deneyim, kurum zaman çizelgesi, İletişim, Erişilebilirlik ve büro bilgileri bloğu ile altbilgi (hiçbiri silinmedi; erişilebilirlik bölümü iletişimin ardına alındı) |

**Bütün site**
- **Başlıklar ve köşeler:** Ortak bölüm başlığı kalın serif ve kısa yeşil çizgi. Keskin köşeler, ince ayırıcılar.
- **Bileşenler:** Mega menüler ve Finansal Dizin menüsü (R03). Hesaplama Merkezi dizini (R03, aynı bileşen). Araç iç ekranları; yazılarda içindekiler.
- **Sayfalar:** Hizmetler, uluslararası, hakkımızda, iletişim ve EN/AR/FA ana sayfaları. RTL'de geometri ve harita ters çevrilmiyor.
- **WhatsApp düğmesi:** SNS yeşili; davranışı SNS-ILETISIM-001/002 ile aynı.
- **İkon ailesi:** 9 özgün sembol, tek dosya `/tasarim/ikonlar.svg`. Pano önizlemede: 16/24/32/40 px, orman zemin, yüksek kontrast.

**Telefon numarası (çelişki):** R04 talimatı "numarayı açık metin yazma" diyor. Serdar Bey ise 19.12.2026 23:39'da "açık metin görünsün" dedi ve canlı sitede ILETISIM-002 böyle. Prototip canlıdaki son kararı izliyor: 0538 515 44 54 açık metin, sağ altta WhatsApp düğmesi. Değişiklik isterseniz tek satırla uygulanır.

## 3. Testler

Testler ayrıntılı olarak önizleme panosunda ve `SNS-UI-010-R03-PROTOTIP-RAPORU.md`de; bu bölüm R04 sonuçlarıdır.

| Test | Durum (20.12.2026 00:15 kontrol noktası) |
|---|---|
| Regresyon (`ui010_regresyon.py`, R04 ana sayfa dahil) | 120 sayfa, 950 kontrol, **0 hata** (URL, başlık, açıklama, canonical, hreflang, JSON-LD, H1, sitemap, llms.txt aynı; 55 hesap sayfasında hesap betikleri birebir) |
| 54 araç dökümü | R03 katmanında ana dalla birebir (fark 0). R04 yalnız ana sayfa ve CSS değiştirdi; **R04 sonrası tekrar ölçümü yarıda bırakıldı** |
| Etkileşim testi (R04 eklemeleriyle: ana sayfa Finansal Dizin araması, bölüm sırası, dokunma alanları) | R03 sürümü 280/0. **R04 turu kontrol noktası için durduruldu; devamda çalıştırılacak** |
| axe | R03 commit'lerinde başarılı (50537898312, 50538985220). **R04 için çalıştırılmadı** |
| LCP/CLS | R03 sonrası ölçüldü (bkz. R03 raporu). **R04 için ölçülmedi** |

## 4. Açık kararlar

1. **Yayın:** Prototip onaylanırsa yayın sırası nasıl olsun? Önerim:
   - (a) A1 Plus kur bandı RTL düzeltmesi hemen;
   - (b) tasarım tek seferde 4 dilde;
   - (c) yayın öncesi şablonlardaki satır içi stillerin temizliği (LCP için).
2. **Giriş geometrisi:** Logo soyutlaması mevcut hâliyle mi kalsın, daha az belirgin mi olsun?
3. **Yazı görselleri:** Temsili geometrik işaretler mi kalsın? İzinli gerçek fotoğraf varsa (ör. kendi çekiminiz) yazı görseli olarak eklenebilir.
4. **Telefon numarası:** Açık metin kalsın mı (şu an), yoksa R04'teki gibi yalnız WhatsApp mı olsun?

## 5. Tamamlama turu (20.12.2026)

> Bu bölüm §3'teki "durduruldu / ölçülmedi" satırlarının yerine geçer. Ana dal (`19aa258`) taslağa çakışmasız alındı. Birleştirme ve yayın yapılmadı.

**Bulunan ve düzeltilen kusurlar**

| Kusur | Düzeltme |
|---|---|
| TR ana sayfada "İletişim bilgileri" başlığı koyu zeminde okunmuyordu | Beyaz başlık, açık yeşil üst etiket |
| EN/AR/FA giriş alanı siyah kalıyordu (A1 Plus'ın `::before` katmanı örtüyordu) | Dört dilde orman yeşili |
| Girişteki WhatsApp bağlantısı 1440 px'te krem alana taşıyordu | Bağlantı satırı metin sütunuyla sınırlandı |
| EN/AR/FA altbilgisi ortalanmış siyah kutuydu | Türkçe sayfayla aynı açık altbilgi |
| Üç sektör sayfasında koyu zemindeki üst etiket 1,97:1 kontrasttaydı | Açık yeşil etiket |
| Mobilde kayan sonuç tablosuna klavyeyle ulaşılamıyordu | Taşan tablo odaklanabilir |
| Girişteki bazı bağlantıların dokunma alanı 24 px'in altındaydı | En az 28 px |
| Başlık yazı tipi yüklenince mobil sayfa 38 px kayıyordu (CLS 0,056) | Kalınlığa özel yedek yazı tipi (tekrarında 0,009–0,013) |

**Sonuçlar (son derleme)**

| Test | Sonuç |
|---|---|
| Regresyon | 120 sayfa, 55 hesap sayfası, 951 kontrol, 0 hata |
| 54 araç dökümü | A1 Plus ile birebir (2410 satır, fark 0). 3 araçta "örnek veri" düğmesi yok: çifte vergilendirme, Incoterms, kur dönüşümü; bunlarda döküm hesap sonucu içermez, hesap kodları regresyonda birebir |
| Etkileşim (4 dil, 360–1920 px) | 341 kontrol, 0 hata |
| İletişim | 849 kontrol, 0 hata |
| axe WCAG 2.2 AA | 119 sayfa × 2 görünüm, 0 bulgu |
| LCP / CLS | CLS bütün sayfalarda ≤ 0,1. **Mobil LCP açık konu**, aşağıda |

**Performans (yerel; ortanca, 5 tekrar; mobil 1,6 Mbps, 150 ms, 4× CPU)**

| Profil | Sayfa | LCP A1 (sn) | LCP R04 (sn) | CLS A1 | CLS R04 | CLS kaydırma A1 | CLS kaydırma R04 | KB A1 | KB R04 |
|---|---|---|---|---|---|---|---|---|---|
| mobil | / | 2.00 | 2.52 | 0.000 | 0.013 | 0.000 | 0.013 | 321 | 342 |
| mobil | /en/ | 1.69 | 2.38 | 0.000 | 0.000 | 0.000 | 0.000 | 240 | 251 |
| mobil | /ar/ | 2.08 | 2.67 | 0.000 | 0.000 | 0.000 | 0.000 | 306 | 316 |
| mobil | /fa/ | 1.84 | 2.62 | 0.000 | 0.000 | 0.000 | 0.000 | 306 | 316 |
| mobil | /hesaplama-merkezi/ | 1.34 | 1.97 | 0.000 | 0.009 | 0.000 | 0.009 | 243 | 319 |
| mobil | /hesaplama-merkezi/ithalat-maliyeti/ | 1.74 | 1.90 | 0.017 | 0.009 | 0.017 | 0.009 | 223 | 301 |
| mobil | /yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/ | 1.59 | 1.86 | 0.000 | 0.009 | 0.000 | 0.009 | 198 | 277 |
| masaüstü | / | 0.62 | 0.65 | 0.001 | 0.002 | 0.001 | 0.002 | 321 | 405 |
| masaüstü | /en/ | 0.51 | 0.52 | 0.000 | 0.001 | 0.000 | 0.001 | 240 | 314 |
| masaüstü | /ar/ | 0.52 | 0.54 | 0.004 | 0.002 | 0.004 | 0.002 | 306 | 379 |
| masaüstü | /fa/ | 0.50 | 0.53 | 0.004 | 0.002 | 0.004 | 0.002 | 306 | 379 |
| masaüstü | /hesaplama-merkezi/ | 0.48 | 0.49 | 0.001 | 0.002 | 0.001 | 0.002 | 243 | 319 |
| masaüstü | /hesaplama-merkezi/ithalat-maliyeti/ | 0.51 | 0.53 | 0.090 | 0.091 | 0.090 | 0.091 | 223 | 301 |
| masaüstü | /yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/ | 0.48 | 0.51 | 0.001 | 0.002 | 0.001 | 0.002 | 198 | 277 |

- TR, AR ve FA ana sayfalarında mobil LCP 2,5 sn sınırını az farkla aştı (2,52 / 2,67 / 2,62 sn).
- Ölçümün bir kısmı ekran görüntüsü alımıyla aynı anda çalıştı; mutlak değerler kesin sayılmamalı. Önceki, çakışmasız ölçümde bu sayfalar 1,55 / 2,28 / 2,18 sn idi (sıkıştırmasız sunucu, yedek yazı tipi düzeltmesinden önce).
- İki ölçümde de EN/AR/FA mobilde A1 Plus'tan 0,4–0,8 sn yavaş. Yayın öncesinde yeniden ölçülmeli ve satır içi stil azaltılmalı.

**Test betiklerinde düzeltilenler:** `ui010_regresyon.py` Windows'ta hesap sayfası denetimlerini sessizce atlıyordu. `ui010_etkilesim_testi.js` Enter sonrası geçişi beklemiyor, geometri çubuklarını tek yerde sayıyordu. Yeni: `ui010_performans.js`, `ui010_sunucu.js`.

**Not:** EN/AR/FA sayfalarında numara görünür metin olarak yok; WhatsApp bağlantısı ve yapılandırılmış veride var. Canlı A1 Plus'ta da böyle; değiştirilmedi.
