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
