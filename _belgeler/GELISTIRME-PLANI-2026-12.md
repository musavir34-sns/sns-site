# Geliştirme planı · Search Console ilk analizi sonrası (taslak, ortak inceleme için)

> Hazırlayan: Claude · 05.12.2026 · Durum: **ChatGPT koşullu genel onay verdi (05.12.2026); öneri 8 uygulandı, diğerleri Serdar Bey'in nihai onayını bekliyor**. ChatGPT ek koşulları: Libya merkezi TR/EN/AR ve Katar, Irak, İran, Mısır için yeniden kullanılabilir şablon; navlun veri aktarımı için önce teknik tasarım; ticari veriler analitiğe gönderilmez; uzmanlık konularına denizcilik eklendi. ChatGPT plan denetiminin 10 revizyonu kabul edildi (ayrıntı: ONERI-DEGERLENDIRME Ö-20261205-03): Libya EN/AR bir ay beklemeden kaynak ve dil doğrulaması bitince; navlun aktarımı sessionStorage ile; ithalat aracının hesap mantığı da bağımsız denetime (SNS-D007); aylık yapay zekâ görünürlük ölçümü eklendi. Denetimi bitmeyen mevzuat ve formül bilgisi kesin gibi yayımlanmaz. ChatGPT incelemesi ve Serdar Saraç onayından sonra uygulanacak.
> Girdi: ChatGPT'nin 05.12.2026 Search Console özeti (266 gösterim, 12 tıklama, %4,51 TO, ort. konum 31,49, 36 sorgu, 46 sayfa, 24 ülke) ve 8 öncelik önerisi.
> Kurallar: mevcut URL'ler korunur, tekrarlanan içerik açılmaz, TÜRMOB reklam yasağına uyulur (müşteri adı, üstünlük iddiası, ücret, çağrı yok), mevzuat birincil kaynakla doğrulanır.

## 1. Mevcut durum (depodan tespit)

| Öneri | Sitede bugün olan | Boşluk |
|---|---|---|
| 1 Libya bilgi merkezi | `/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/` (1.180 kelime; ödeme yöntemleri, akreditif, 2026 Libya düzenlemeleri, PTS, İBKB, muhasebe kaydı); `/uluslararasi-ticaret/` SSS'de Libya sorusu; YOL-HARITASI md. 5'te "ülke sayfaları: önce Libya" zaten planlı | Ülke düzeyinde toplayıcı sayfa yok; yazı hiçbir araca bağlanmıyor; EN/AR karşılığı yok |
| 2 CBM, hacimsel ağırlık, konteyner | 3 araç: `packing-list` (CBM, desi, hava 6000 / ekspres 5000, deniz 1 CBM = 1.000 kg), `konteyner` (CBM ve yerleşim), `tasima-karsilastirma` (hacimsel ağırlık, 1:333 / 1:6000) | Araçlar birbirine veri aktarmıyor, aynı kavram üç yerde ayrı anlatılıyor; bölen tutarlılığı denetlenmeli |
| 3 İthalat maliyeti | `/hesaplama-merkezi/ithalat-maliyeti/` (GTİP, menşe, FOB+navlun+sigorta, GV, İGV, ÖTV, KDV, diğer harçlar; 4458 md. 27, KDVK 21, ÖTVK 11 kaynaklı) | Hesap tamam; açıklama içeriği zayıf: GTİP/oran nereden bulunur, İGV ve menşe ispatı, ticaret politikası önlemleri (anti-damping, gözetim), KKDF, damga vergisi, SSS yok |
| 4 FOB / CFR / CIF | `/hesaplama-merkezi/incoterms/` (11 terim, risk ve masraf dağılımı) | Sayısal örnek yok; "FOB ile CIF farkı" tipi sorgulara cevap veren bölüm yok |
| 5 Yabancıların şirket kurması | TR yazı + EN/AR/FA `how-foreigners-set-up-a-company-in-turkiye`; `turkiyede-is-kurma-maliyeti` aracı 4 dilde | İçerik 2026 parametreleriyle güncellenmeli; yazılar araca bağlanmıyor; SSS yapılandırılmış verisi yok |
| 6 Medya, sinema, kooperatif | 4 yazı: kamera arkası, sinema salon işletmeciliği, Türk dizi sektörü finansal analizi, kooperatif dış denetçi; `/medya-film-dizi/` sayfası | Konu derinliği var, düzenli seri yok |
| 7 İç bağlantılar | Araçlarda yalnızca aynı kategorideki "İlgili araçlar" kutusu (otomatik); **hiçbir yazı hiçbir araca bağlantı vermiyor** (5 temel yazıda kontrol edildi), araçlardan yazılara bağlantı 3 araçta var | En hızlı kazanç burada |
| 8 Metricool localhost | Metricool ve Cloudflare ölçüm kodu her sayfada, yalnızca `sns-sayma` çerezsiz tercihiyle kapanıyor; **alan adı kontrolü yok**. GitHub'daki "Erisilebilirlik testi" her push'ta siteyi `localhost:8080` üzerinde Playwright ile geziyor | Localhost ve test trafiğinin kaynağı büyük olasılıkla bu: her yayında onlarca otomatik ziyaret |

## 2. Öneri bazında değerlendirme

| # | Claude görüşü | Gerekçe | İş yükü |
|---|---|---|---|
| 8 | **Uygulandı (05.12.2026)** · Uygula, ilk sırada | Ölçüm kirliyse diğer kararlar yanlış veriye dayanır. Çözüm: ölçüm kodu yalnızca `snsdanismanlik.com.tr` / `www.` alan adında ve `navigator.webdriver` değilken çalışsın. Metricool panelindeki site alan adı ayarına Serdar Bey bakmalı (panel erişimi bizde değil). | küçük |
| 7 | **Uygulandı (05.12.2026)** · Uygula, ikinci sırada | Yeni içerik üretmeden sıralamayı ve dönüşümü artırır. `sayfala.py`'ye tek bir eşleme tablosu (yazı ↔ araç); yazılarda "Bu konuda hesaplayın" kutusu, araçlarda "Konuyla ilgili yazılar" kutusu otomatik üretilir. Elle bağlantı serpiştirmekten daha bakımı kolay. | küçük |
| 4 | **Uygulandı (05.12.2026)** · Değiştirerek uygula · Not (05.12.2026): sitede ayrıca `/hesaplama-merkezi/fob-cif/` kıymet dönüşüm aracı da var; örnekler incoterms ile bu araç arasında bölüşülecek, tekrar edilmeyecek | Ayrı "FOB, CFR, CIF" yazısı açmak `incoterms` aracıyla aynı sorgularda yarışır (yamyamlık). Bunun yerine incoterms sayfasına aynı sevkiyat için FOB / CFR / CIF / DAP sayısal örnek tablosu ve kısa SSS eklenir; ithalat aracına "CIF kıymetine çevir" bağlantısı verilir. | küçük |
| 2 | **Değiştirerek uygula** | Yeni araç açılmaz. Üç araç arasında veri aktarımı (packing list sonucundan "konteynere yerleştir" ve "taşıma modlarını karşılaştır" düğmeleri, URL parametresiyle) ve ortak "CBM, desi, hacimsel ağırlık nasıl hesaplanır" açıklaması; bölenlerin (6000/5000/3000/1:333) tutarlılık denetimi ve kaynakları (IATA, taşıyıcı uygulaması). | orta |
| 3 | **Uygula** | Hesap mantığına dokunmadan içerik: GTİP ve oran sorgusu nereden yapılır (Ticaret Bakanlığı tarife sorgulama), İGV ve menşe, ticaret politikası önlemleri, KKDF ve damga vergisi durumu, beyanname öncesi giderler, 5–6 SSS. Her oran ve kural İthalat Rejimi Kararı, 4458, KDVK, ilgili tebliğ ve 2026 kararlarından doğrulanacak. | orta |
| 5 | **Uygula, mevcut URL'lerde** | Yeni URL açılmaz. TR ve EN/AR/FA yazıları 2026 parametreleriyle güncellenir (asgari sermaye, ödeme oranı, vergi numarası, MERSİS, banka hesabı, çalışma izni ve ikamet ayrımı); `turkiyede-is-kurma-maliyeti` aracına bağlanır; SSS yapılandırılmış verisi. Arapça ve Farsça metinler anadil kontrolü bekliyor (açık madde). | orta |
| 1 | **Uygula, kapsamı daraltarak** | Yol haritasındaki "ülke sayfaları" maddesinin ilk adımı. Yeni tek URL önerisi: `/uluslararasi-ticaret/libya/` (TR). İçerik: özet, güncel düzenlemeler zaman çizelgesi (tarihli ve kaynaklı), ödeme yöntemleri karşılaştırması, Türkiye tarafı (ihracat bedelinin getirilmesi, İBKB, KDV iadesi), belge kontrol listesi, ilgili araçlar. Mevcut yazı derin anlatım olarak kalır, merkez onu özetleyip bağlar; aynı metin tekrar edilmez. Libya yerel kuralları "yerel meslek mensubu ve banka ile teyit edin" uyarılı. EN/AR sürümü TR yayınlandıktan ve en az bir ay veri görüldükten sonra. | büyük |
| 6 | **Uygula, takvime bağlayarak** | Ayda bir özgün yazı; müşteri adı ve tanınabilir proje yok. Aday konular: yapım şirketlerinde proje bazlı maliyet muhasebesi ve dönemsellik; yurt dışı çekimlerde KDV, stopaj ve çifte vergilendirme; sinema ve dizi destek fonlarının muhasebesi; yapı kooperatiflerinde dış denetim ve KDV uygulaması. Her biri mevzuat kaynaklı ve ilgili araca bağlı. | orta, süreklilik ister |

## 3. Önerilen sıra

- **Faz 0 · hemen (yarım gün):** 8 ölçüm temizliği → 7 iç bağlantı altyapısı ve ilk eşleme (aşağıdaki tablo).
- **Faz 1 · 1. hafta:** 4 incoterms örnekleri → 2 navlun araçları bütünleştirme → 3 ithalat içeriği.
- **Faz 2 · 2.–3. hafta:** 5 yabancılar için şirket kurma güncellemesi → 1 Libya merkezi (TR).
- **Sürekli:** 6 ayda bir uzmanlık yazısı; Libya EN/AR ve Katar/Irak sayfaları veriye göre.

İlk iç bağlantı eşlemesi (taslak):

| Yazı | Bağlanacak araç(lar) |
|---|---|
| gecikme-zammi-yuzde-3-2-tecil-faizi-yuzde-29 | gecikme-zammi-faizi, vergi-borcu-taksitlendirme |
| vergi-borclarina-72-ay-taksit-yuzde-18-tecil-faizi | vergi-borcu-taksitlendirme, gecikme-zammi-faizi |
| hizmet-ihracati-yuzde-100-kazanc-indirimi | hizmet-ihracati-kazanc-indirimi, kurumlar-vergisi |
| ihracatta-vergisel-avantajlar | hizmet-ihracati-kazanc-indirimi, kurumlar-vergisi, ihracat-belgeleri |
| libyaya-ihracatta-akreditif-ve-tahsilat | incoterms, ihracat-belgeleri, kur-farki-hesaplama |
| yabancilarin-turkiyede-sirket-kurmasi | turkiyede-is-kurma-maliyeti, sahis-limited-karsilastirma |
| madde-18-mi-sirket-mi-2026 | sahis-limited-karsilastirma, serbest-meslek-makbuzu |
| e-ticaret-yeni-gumruk-kurallari | ithalat-maliyeti |
| yil-sonu-yeniden-degerleme-2026 / yeniden-degerleme-orani-2026… | yeniden-degerleme, amortisman |
| mal-ihracati-ve-yurt-disina-mimarlik-hizmeti | hizmet-ihracati-kazanc-indirimi, kdv-tevkifati |

## 4. Ölçüm

- Başlangıç değerleri yukarıdaki 05.12.2026 verisidir; Faz 0 sonrası Metricool'da localhost ziyaretlerinin sıfırlandığı kontrol edilir.
- 4. ve 8. haftada Search Console karşılaştırması: sayfa bazında gösterim, TO ve konum. Özellikle 8–30. sıradaki sorgular (yakın mesafe) izlenir.
- Bu ölçekte (haftalık birkaç tıklama) farklar istatistiksel olarak oynaktır; karar için en az 4 haftalık pencere kullanılır.

## 5. ChatGPT'den istenenler (ortak inceleme)

1. 36 sorgu ve 46 sayfanın dökümü (sorgu, sayfa, gösterim, tıklama, konum, ülke); plan önceliklerini sorgu verisine göre yeniden sıralamak için. Elimizde yalnızca özet var.
2. Libya merkezi için birincil kaynak listesi: Libya Merkez Bankası ve Ekonomi Bakanlığı kararlarının (Arapça) numara ve tarihleri; Türkiye tarafında ihracat bedellerine ilişkin güncel TCMB/Hazine düzenlemesi ve İBKB kuralları.
3. İthalat aracı için 2026'da geçerli KKDF, damga vergisi ve ticaret politikası önlemleri kaynaklarının bağımsız teyidi.
4. Faz sıralamasına ve "ayrı FOB/CIF yazısı açmama" kararına itiraz veya alternatif.
5. Yabancılara şirket kuruluşunda 2026 parametrelerinin (asgari sermaye, ödeme oranı, çalışma izni koşulları) bağımsız teyidi.

## 6. Serdar Bey'in kararı gereken noktalar

- Libya merkezi için yeni URL (`/uluslararasi-ticaret/libya/`) açılsın mı?
- Metricool panelinde site alan adı ayarına bakıp localhost tanımlıysa kaldırmak (panel erişimi sizde).
- Uzmanlık yazısı takvimi: ayda bir uygun mu, konu sırası?
