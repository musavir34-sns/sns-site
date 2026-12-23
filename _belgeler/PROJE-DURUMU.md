# SNS ana proje durum tablosu

> Son güncelleme: 20.12.2026 · Nerede kalındı: `DEVAM.md` · Ana takip sürümü: **SNS-MASTER-R11** (19.12.2026) · R11 raporu: `SNS-MASTER-R11-RAPORU.md` · Önceki: R10 (19.12.2026), R09 (19.12.2026, `SNS-MASTER-R09-RAPORU.md`), R08 (12.12.2026 kontrol noktası, 19.12.2026 haftalık rapor `SNS-MASTER-R08-DURUM-RAPORU.md`) · Toplu denetim: `SNS-MASTER-R07-DENETIM-RAPORU.md` · R10 raporu: `SNS-MASTER-R10-RAPORU.md`
> Bu dosya herkese açık depodadır: müşteri adı, özel LinkedIn istatistikleri, erişim bilgisi ve kişisel bilgi içermez.
> Ayrıntılı karar kaydı: `ONERI-DEGERLENDIRME.md` · Yol haritası: `YOL-HARITASI.md` · Değişiklikler: `DEGISIKLIK-GECMISI.md` · SEO: `SEO-GEO-DURUMU.md`

**R09–R11 sabit kuralları:** Logo değişmez; yayındaki tasarım SNS Signature R05'tir (20.12.2026), onaysız yeni tasarım açılmaz. Geri dönüş dalları silinmez. Kod değişiklikleri ayrı dalda hazırlanır; test ve onay olmadan canlıya alınmaz. Canlı hesap motorları ve `HM.sayi` değişmez; resmen açıklanmamış değer tahmin edilmez. Formül ve testler onaylanmadan hesap düzeltmesi yayımlanmaz (R11).

## 1. Proje kalemleri

| Kod | Konu | Durum | Kanıt (commit / CI / test) | Son işlem | Sıradaki adım |
|---|---|---|---|---|---|
| SNS-D011 | 2027 parametre altyapısı | 🔄 Prototip **taslak dalda, ana dala birleştirilmeyecek (R10)**; R10 düzeltmeleri yapıldı (P-16 üç oran, sınır günleri, takvim/rakam doğrulaması, matrah reddi, teyit durumu) | Main `09c1b96`; dal `taslak/d011-parametre-deposu` `6065ec5`: 338 kontrol, Python/JS 150/150, 27 sınır günü, 23 geçersiz girdi, 0 hata; resmi 13 · teyit_bekliyor 14; envanter testi 0 hata | 19.12.2026 | ChatGPT denetimi; `teyit_bekliyor` kayıtların resmî teyidi |
| SNS-D001 | Search Console analizi ve içerik öncelikleri | 🟡 07–21.12.2026 karşılaştırması yapıldı (22.12.2026): Search Console 7 tıklama/790 gösterim, Metricool 43 ziyaret/75 görüntüleme; Google tıklamaları iki kaynakta uyumlu. Cloudflare oturumu kapalı, veri alınamadı | `ONERI-DEGERLENDIRME.md` › SNS-MASTER-R09 madde 4; `LIBYA-YAZI-REVIZYON-ONERISI.md` §4 | 22.12.2026 | Cloudflare verisi; başlık/açıklama iyileştirme önerileri onay bekliyor |
| SNS-D002 | Libya yazısı | ✅ Yayında (06.12.2026); R11: 750.000 USD eşiği kaynağı kaydedildi (Trablus Ticaret Müşavirliği 29.10.2026, ChatGPT teyidi) | `34c7797`; `76a9153` | 19.12.2026 | Açık kalemler `LIBYA-ACIK-MADDELER-2026-12-06.md` |
| SNS-D003 / D007 | İthalat Maliyeti 2.0 | 🕓 ChatGPT bağımsız mevzuat denetimi bekleniyor; regresyon dalı ve canlı motor korunuyor (R09 madde 8) | Plan R04 (`ad514ee`); dal `taslak/ithalat-2.0-regresyon` `a23e673` (66/66 taslak senaryo; sayı eşliği 48/48, doğru sonuç 17/48); takip ✅1 · 🟡7 · 🔎9 = 17 | 12.12.2026 | ChatGPT'nin beş araştırma dosyası ve toplu uygulama talimatı |
| SNS-D005 | Yabancıların şirket kuruluşu (EN yazı) denetimi | 🕓 Açık; LinkedIn öne çıkanlarına eklenmesi bu denetime bağlı | LinkedIn planı madde 8 (özel dosya) | 05.12.2026 | ChatGPT denetimi |
| SNS-D006 | Navlun formüllerinin bağımsız denetimi | 🕓 Kaydedildi; uygulamaya başlanmadı (R10 madde 6) | — | 19.12.2026 | ChatGPT talimatı bekleniyor |
| SNS-D004 | SEO, AEO ve GEO | 🔄 Denetim + llms.txt tamam; O-14, O-15 ertelendi; `SEO-GEO-DURUMU.md` 19.12'de güncellendi | `7e20431`; SEO alanları 119 sayfada değişmedi | 19.12.2026 | Onay sonrası başlık/açıklama, datePublished, sameAs |
| SNS-D008 / Öneri 1 | Libya ülke rehberi (TR) | ⏸ Taslak, yayında değil; yürürlük tarihleri 19.12'de yeniden kontrol edildi (değişiklik yok) | Dal `taslak/libya-rehberi` `4e78f03` | 19.12.2026 | ChatGPT denetimi olmadan yayımlanmaz; 31.12.2026 / 31.01.2027 / 31.03.2027 tarihleri izleniyor |
| SNS-KV-001 | Gizlilik ve çerez açıklamaları | 🔄 R11: IP 36 saat teyitli; yurt dışı aktarım dayanağı belgelendi (`KVKK-YURTDISI-AKTARIM-R11.md`, seçenek A–D). Dört dilde revize taslak hazır (R10): Metricool veri kategorileri sağlayıcı koşullarına göre (IP en çok 36 saat tanımlanabilir); depolama anahtarları koddan doğrulandı; **onay bekliyor**. Yayındaki "IP adresini saklamaz" ifadesi yanlış | `48e6b3f`; `KVKK-HAZIRLIK-R10.md`; `76a9153` | 19.12.2026 | Aktarım dayanağı seçimi (Serdar Bey + ChatGPT) → ayrı dalda 4 dil |
| SNS-BOT-DUY | TÜRMOB/İSMMMO duyuru botu | 🔄 **Yayın onayı bekliyor** (R11): okunamayan yılın eski kayıtları korunuyor; yalnız resmî alan adları; GitHub deneme okuması TÜRMOB 9 · İSMMMO sirküler 97 · İSMMMO 12 kayıt | Dal `taslak/duyuru-botu-ismmmo` `0c0d6bf`; 29 kontrol, 0 hata; çalıştırma 50502453000 | 19.12.2026 | Onay → birleştirme → ilk zamanlı çalışma kontrolü |
| SNS-HM-GZ | Gecikme zammı aracı (oran tablosu + Seri A/1 yöntemi) | ⚠ Canlı araçta 2018–2019 üç oran eksik; ay içinde ağırlıklı ortalama ve yuvarlanmamış günlük oran kullanılıyor. R11 motoru (tam ay dönem başı oranı, kesir günlük oran, 6 hane yukarı yuvarlama) **taslak dalda, onay bekliyor**; geçici uyarı ayrı dalda | Dal `taslak/gecikme-zammi-oranlari` `2efdd12`: 51 kontrol, 0 hata, Örnek 9 = 20,28 TL; axe 50500548620 ✅ · uyarı `taslak/gecikme-zammi-uyari` `73ae02a`, axe 50500623601 ✅ | 19.12.2026 | Formül/test onayı → yayın (veya önce uyarı) |
| SNS-HM-TF | Vergi borcu taksit aracı (P-17) gün esaslı tecil faizi | 🔄 R11: gün esaslı motor **taslak dalda** (taksit × % × gün / 36.000; başvuru tarihi alanı; fiilî ödeme; %18 korunuyor). Yayındaki ay esaslı hesap ilk taksitte faizi düşük gösteriyor (örnek 1 M TL: 403.500 → 432.775,49 TL) | Dal `taslak/tecil-faizi-gun-esasli` `e31cf84`: 13 kontrol, 0 hata, Seri A/1 Örnek 1 = 601,34 TL; axe 50500799641 ✅; `P17-TECIL-DENETIMI.md` | 19.12.2026 | ChatGPT formül/test onayı → Serdar Bey onayı → yayın |
| SNS-HM-KV | Kurumlar vergisi aracı 32/8 metni (P-20) | 🔄 **Yayın onayı bekliyor** (R11): R10 metni kabul edildi; 2026/2027 farkı ayrı kutuda; formül değişmedi | Dal `taslak/kurumlar-vergisi-metin` `7a69b59`; axe 50502595704 ✅ | 19.12.2026 | Onay → yayın |
| SNS-HM-IB | İhracat belgeleri aracı isteğe bağlı taslak saklama (KVKK) | 🔄 **Onay bekliyor** (R11): "Taslağı bu cihazda sakla" varsayılan kapalı; iki adımlı "Tüm taslağı temizle" | Dal `taslak/ihracat-belge-taslak` `12006ce`; 13 kontrol, 0 hata; axe 50502748132 ✅; 54 araç dökümünde yalnız bu araç farklı | 19.12.2026 | Onay → yayın |
| SNS-SOSYAL-001 | Web, LinkedIn ve Facebook düzenli bilgilendirme (yeniden başlatma) | 🔄 Durum kontrolü tamam (son Facebook 05.12, son LinkedIn 07.12; Metricool'da LinkedIn **bağlı değil**); ortak haftalık takvim (21.12.2026–17.01.2027, haftada iki paylaşım R11'de kabul) ve 3 taslak (Libya PTS 750.000 USD eşiğiyle, %18 tecil, 2027 parametreleri) **onay bekliyor**; R11 paketinde; onaysız yayın yok | Taslak belge (Claude Docs, özel); duyuru botu düzeltmesi `taslak/duyuru-botu-ismmmo` | 19.12.2026 | Serdar Bey onayı → Metricool'da zamanlama; LinkedIn'in Metricool'a bağlanması |
| SNS-YZ-BAE | Türkiye–BAE (Dubai) ÇVÖA yazısı (TR/EN/AR/FA) | 🕓 ChatGPT metni bekleniyor; mevzuat ön kontrolü başladı (RG 27.12.1994/22154; md. 10; GVK mük. 20/D) | — | 19.12.2026 | Metin gelince ayrı taslak dal, 4 dil önizleme, denetim paketi; onaysız yayın yok |
| SNS-ILETISIM-001 | Kurumsal iletişim hattı: eski cep numarası kaldırıldı, WhatsApp Business bağlantıları | ✅ **Yayında (19.12.2026)**: eski numara 4 dilde bütün aktif kaynaklardan (HTML, şablon, schema, llms.txt, bülten PDF'leri) kaldırıldı; yeni numara açık metin değil, yalnız wa.me bağlantısı; sağ altta sabit WhatsApp düğmesi (harici hizmet/çerez yok, 4 dilde hazır mesaj ve erişilebilirlik etiketi); schema `telephone` → `contactPoint`; 0212 444 88 87 sabit hat korundu | Geri dönüş `geri-donus/iletisim-001-oncesi` (`b26745e`); yayın `179fead`; `araclar/iletisim_testi.js` 897 kontrol, 0 hata (16 sayfa × 3 görünüm); 54 araç dökümü ana dalla birebir; 154 JSON-LD geçerli; 4.687 iç bağlantı, 0 kırık; axe 50534082723 ✅ (119 sayfa × 2 görünüm); Pages 50534832226 ✅; canlı kontrol 14 adres, eski numara 0 | 19.12.2026 | Google İşletme Profili ve sosyal medya profillerindeki numaranın Serdar Bey tarafından güncellenmesi |
| SNS-ILETISIM-002 | Tek numara 0538 515 44 54: hem yazılı (tel:) hem WhatsApp | ✅ **Yayında (19.12.2026)**: Serdar Bey kararı ("sadece 538 kalsın", numara yazılı mı WhatsApp mı sorusuna "ikisi de"). 0212 444 88 87 tüm sayfalardan ve KVKK metninden kaldırıldı; numara yazılı ve tel:+905385154454, WhatsApp düğmesi aynı hatta. Bu karar SNS-ILETISIM-001'deki "açık metin yok" kuralının ve yayına alınmamış `taslak/iletisim-001b` dalının (numarayı gizleyen) yerine geçer; o dal birleştirilmemeli. Bülten PDF'leri o daldan alındı (0212 444 yok, WhatsApp bağlantılı; numara yazısı yok), sonraki PDF üretiminde `sayfala.py` altbilgisindeki 0538 de PDF'e girer. |
| SNS-UI-010 | SNS Signature tasarımı (R04 bütünleşik prototip) | ❌ **R04 görsel değerlendirmeden geçmedi** (teknik sonuçlar geçerli); yerini R05 aldı | Dal `taslak/ui010-signature-r04`; regresyon 951/0, 54 araç fark 0, etkileşim 341/0, iletişim 849/0, axe 119 sayfa × 2 görünüm 0 bulgu; mobil LCP açık (TR/AR/FA 2,5–2,7 sn, kesin değil); `SNS-UI-010-R04-PROTOTIP-RAPORU.md` §5 | 20.12.2026 | Serdar Bey görsel incelemesi → mobil LCP → açık "yayınla" talimatı |
| SNS-UI-010-R05 | SNS Signature R05 (bütün site, dört dil) | ✅ **Yayında (20.12.2026)**, Serdar Bey onayı | Yayın `5c34feb`; regresyon 952/0, 54 araç fark 0, etkileşim 422/0, iletişim 897/0, axe 0; canlıda 133 adres aynı; rapor `SNS-UI-010-R05-RAPORU.md` | 20.12.2026 | 21–23.12 kur botunun ilk R05 çalışması izlenecek |
| SNS-YZ-2027-DUBAI | İki yeni yazı: "2027'ye Girerken Şirketlerin Yapması Gereken 10 Mali Hazırlık" ve "Dubai–Türkiye Arasında Ticaret ve Vergilendirme" (ChatGPT taslağı, Claude mevzuat ve kaynak kontrolü) | ✅ **Yayında (20.12.2026)**, Serdar Bey "yayınla" | 18 dış kaynak bağlantısı tarayıcıda açıldı; 54 araç fark 0, axe 0, kırık iç bağlantı yok; Gündem bandında en eski iki yazı banttan çıktı (listede duruyor); rapor `SNS-YZ-2027-DUBAI-RAPORU.md`; geri dönüş `yedek/2026-12-20-yz-2027-dubai-oncesi` | 20.12.2026 | 2027 hadleri resmi tebliğle yayımlanınca yazı 1 güncellenir; SNS-YZ-BAE gelirse yazı 2'ye bağlanır |
| SNS-UI-011 | Önemli Gelişmeler yayın sistemi (ana sayfa öne çıkan haber, /onemli-gelismeler/ arşivi, Gündem filtresi) ve ilk haber: 2027 asgari ücret | ✅ **Yayında (22.12.2026)**, Serdar Bey yayın onayı 21:49 · 22:04 | ÇSGB resmî tablosuyla teyit; türetilen tutarlar ön hesaplama; rapor `SNS-UI-011-RAPORU.md`; geri dönüş `yedek/2026-12-22-ui011-oncesi` | 22.12.2026 | Resmî Gazete kararı, SGK genelgeleri, asgari ücret desteği, imalat 5 puan, 2027/1 kıdem tavanı yayımlanınca haber güncellenir; hesap araçlarının 2027 yıl geçişi ayrı iş |
| SNS-MEVZUAT-001 | TÜRMOB/İSMMMO sirküler kontrolü: SGK %18 tecil (Genelge 2026/24) 72 ay ve gecikme zammı yazılarına; izahat zammı; 2027 hadleri mekanizması, tecil süreleri ve açıklanan 2027 asgari ücreti 2027 hazırlık yazısına | ✅ **Yayında (22.12.2026)**, Serdar Bey "yayınla" 22:21 | Rapor `SNS-MEVZUAT-SIRKULER-2026-12-RAPORU.md`; 21.12.2026 TÜRMOB 138–146 sirkülerleri bu üç yazıyı etkilemiyor (144: YN ÖKC kağıt çıktı zorunluluğu bilgi fişi yazısında ayrıca değerlendirilecek) | 22.12.2026 | Duyuru botunun İSMMMO mevzuat sirkülerlerini alması ayrı onay bekliyor |
| SNS-YZ-BILGIFISI-600 | "Bilgi fişi kalkıyor" yazısına 600 sıra no.lu VUK GT (RG 16.12.2026/33462) YN ÖKC kâğıt çıktı zorunluluğu (5. bölüm) ve yazarkasa POS kullananlar için yıl sonu servis kontrol listesi (6. bölüm) | ✅ **Yayında (22.12.2026)**, Serdar Bey "ekle yayınla" 22:54 | TÜRMOB 2026/144; Resmî Gazete metni doğrulandı; axe 0, kırık bağlantı yok | 22.12.2026 | GİB teknik kılavuzu (ynokc.gib.gov.tr) yayımlanınca çıktı biçimi; TÜRMOB 2026/145 (VUK 601, YN ÖKC kayıt/servis) ayrıca değerlendirilebilir |
| SNS-UI-005 | Kur bandı güncelliği | ✅ Yayında (19.12.2026) | `dec232b`; Pages 50478067665 | 19.12.2026 | 21–23.12 izlendi (23.12.2026): JS güncellik kuralı doğru çalışıyor; denetim önerisi bekliyor |
| SNS-UI-001 / kur | Kur botu güncel HTML üretir | ✅ Denetim düzeltmesi yayında (23.12.2026, Serdar Bey onayı 21:58): bantlar satır konumundan bağımsız karşılaştırılıyor. 21–23.12 bültenleri yalnız `kurlar.json` olarak işlenmişti; 23.12 sayfaları düzeltmeyle birlikte denetimden geçerek yeniden üretildi | `6f41a9f`, `3798c7e`, `4dc583a`; düzeltme `7ad11f7`; geri dönüş `yedek/2026-12-23-kur-denetimi-oncesi`; `ONERI-DEGERLENDIRME.md` › R09 madde 9 | 23.12.2026 | 24.12 bülteninde commit mesajı "TCMB kurlari ve sayfa kur bandi" olmalı |
| SNS-UI-009 | Hakkımızda profil fotoğrafı kadrajı | 🕓 Orijinal yüksek çözünürlüklü fotoğraf bekleniyor | Sitedeki görsel 360×360, zaten sıkı kırpılmış | 19.12.2026 | Fotoğraf gelince önce/sonra onaya |
| SNS-UI-001 | A1 Plus kurumsal tasarım | ✅ 11–20.12.2026 arasında yayındaydı; yerini SNS Signature R05 aldı | `c264205`, `f4345dc`; axe temiz | 11.12.2026 | — |
| SNS-UI-008 | Yazı tiplerinin yerel barındırılması | ✅ Yayında (11.12.2026); gizlilik metni düzeltmesi 12.12'de yapıldı | `5acd1bd`, `4c593c8`; `48e6b3f` | 12.12.2026 | — |
| SNS-UI-006 | Mobil ve dil denetimi | ✅ Düzeltmeler yayında (12.12.2026) · Farsça unvan ve TR `tel:` biçimi ertelendi | `7e20431`; axe 48962266257 | 12.12.2026 | Onay bekleyen küçük kalemler |
| SNS-R07-GS | R07 gün sonu düzeltmeleri | ✅ Yayında (12.12.2026) | `7e20431`; Pages 48963006297 | 12.12.2026 | — |
| SNS-D007-28 | İthalat 2.0 adım 1: tutarlar URL'den kaldırıldı | ✅ Yayında (11.12.2026) | `32540c8`; gizlilik testi 28/28 | 11.12.2026 | — |
| Öneri 8 | Test trafiği ayrıştırması | ✅ Uygulandı (05.12.2026); 10–11.12 Metricool günleri eksik veri | `fff5498` | 14.12.2026 | — |
| SNS-LI-001 | LinkedIn kişisel profil | 🕓 Mobil göz kontrolü (Serdar Bey) | Ayrıntı depoda değil | 05.12.2026 | 04.01.2027 ölçüm |
| G-2026-01 | Libya LinkedIn duyurusu | ✅ Yayımlandı (07.12.2026); 7 günlük ölçüm alındı | Özel takip dosyası | 14.12.2026 | 06.01.2027 (30 gün) |

## 2. Analitik dönemi

- **Analitik başlangıç dönemi: 07.12.2026.** Test trafiği filtresi 05.12.2026'da yayımlandı (`fff5498`); 06.12 geçiş günü sayılır.
- 07.12 öncesi veriler silinmez; dönem karşılaştırmalarında ve oran hesaplarında kullanılmaz.
- Metricool'da 10.12.2026 (0) ve 11.12.2026 (düşük) "eksik veri" sayılır (14.12 kontrolünde düzelmedi).
- Ölçüm araçları: Cloudflare Web Analytics ve Metricool; 19.12.2026 canlı ölçümde sitede 0 çerez.

## 3. Kur verisi ilkeleri (SNS-MASTER-R04 madde 2, SNS-UI-005 ile güncel)

- Sitede gösterilen tarih **TCMB bülten tarihidir**; hafta sonu ve resmî tatilde son geçerli bülten kalır.
- "Güncel değil" uyarısı yalnız bülten en az 2 TCMB iş günü eskiyse gösterilir (hafta sonu ve resmî tatiller sayılmaz).
- Kur güncellemesi `dateModified`, sitemap `lastmod` ve canonical yapısını değiştirmez (denetim betiği zorunlu kılar).
- TCMB'ye ulaşılamazsa mevcut veri korunur; sayfa üretimi ya da denetim başarısızsa yalnız `kurlar.json` kaydedilir.
- Farklı kaynaklardan gelen kurlar TCMB verisi olarak gösterilmez; Libya resmî kuru ile paralel piyasa kuru ayrı tutulur.

## 4. Bekleyen kararlar ve beklenen çalışmalar

**Serdar Bey:**
- Taslak dallar: `taslak/gecikme-zammi-oranlari` (canlı araç düzeltmesi, öncelikli), `taslak/duyuru-botu-ismmmo`, `taslak/kurumlar-vergisi-metin`. `taslak/d011-parametre-deposu` R10 gereği birleştirilmeyecek.
- KVKK dört dil revize taslak — `KVKK-HAZIRLIK-R10.md`; vergi borcu taksit aracı metin önerileri — `P17-TECIL-DENETIMI.md`.
- SNS-UI-009 için orijinal fotoğraf; YouTube kanal adı/kullanıcı adı değişikliği; Apple İşletme girişi.
- Farsça H1 / mesleki unvan önerisi; LinkedIn mobil göz kontrolü; Libya yazısı için Search Console URL denetimi.

**ChatGPT:**
- İthalat 2.0 §10: 9 açık (🔎) ve 7 kısmen doğrulanmış (🟡) kalemin kaynaklı sonuçları ve beş araştırma dosyası.
- Parametre deposu prototipi ve `arac_kaydi` teyitli değerlerin bağımsız denetimi.
- Libya rehberi taslağının kaynak denetimi; KVKK metin taslaklarının hukuki ifade denetimi.
- SNS-D005 denetimi; SNS-D006 navlun formülleri denetimi talimatı; tecil faizinin gün esaslı hesap teyidi; KVKK yurt dışı aktarım değerlendirmesi.

**Planlı kontroller:** 21.12.2026 analitik karşılaştırması (Search Console, Metricool, Cloudflare); 21–23.12.2026 kur botu izlemesi; 22.12.2026 haftalık mevzuat taraması; 28.12 ve 05–11.01 uzlaşma hatırlatmaları; 01.01.2027 bülten; 04.01 ve 06.01.2027 LinkedIn ölçümleri; 06.01.2027 Ocak rakam kontrolü; 22.01.2027 alan adı transferi.

## 5. Geri dönüş noktaları (silinmez)

| Dal | Commit | Anlamı |
|---|---|---|
| `yedek/2026-12-20-r05-oncesi` | `19aa258` | SNS Signature R05 yayınından hemen önceki canlı sürüm (A1 Plus) |
| `yedek/2026-12-19-ui005-oncesi` | `7e8228a` | SNS-UI-005 kur bandı düzeltmesinden hemen önceki sürüm |
| `yedek/2026-12-12-r07-gunsonu-oncesi` | `c70bccb` | R07 gün sonu düzeltmelerinden hemen önceki sürüm |
| `yedek/2026-12-12-kv001-oncesi` | `ad514ee` | Gizlilik metni düzeltmesinden önceki sürüm |
| `yedek/2026-12-11-ui008-oncesi` | `6379814` | Yerel yazı tiplerinden hemen önceki sürüm |
| `yedek/2026-12-11-a1plus-oncesi` | `e9a06b4` | A1 Plus yayınından hemen önceki canlı sürüm |
| `yedek/2026-12-06-yayin-oncesi` | `01f5fa6` | R05 öncesi |
| `yedek/2026-12-06-ui001-oncesi` | `557be4b` | SNS-UI-001 başlangıcı öncesi |

Taslak dallar (canlıda değil): `taslak/ui010-signature-r03`, `taslak/ui010-signature-r04`, `taslak/d011-parametre-deposu`, `taslak/duyuru-botu-ismmmo`, `taslak/gecikme-zammi-oranlari`, `taslak/kurumlar-vergisi-metin`, `taslak/libya-rehberi`, `taslak/ithalat-2.0-regresyon`. Eski deneme dalı `deneme/ui008-ipucu` korunuyor.

## 6. Sürüm geçmişi (özet)

| Sürüm | Tarih | Özet |
|---|---|---|
| R10 | 19.12.2026 | ChatGPT 25 numaralı paketi inceledi; D011 depo düzeltmeleri; gecikme zammı aracında 3 eksik oran (taslak düzeltme); duyuru botu hata senaryoları; P-17 denetimi; P-20 metni; KVKK dört dil taslağı; D006 = navlun formülleri denetimi |
| R09 | 19.12.2026 | D011 önceliği; P-15/P-20; envanter testi ve parametre deposu prototipi; duyuru botu araştırması; Libya tarih kontrolü; Metricool çerez araştırması ve KVKK taslakları; belge temizliği |
| R08 | 12.12 / 19.12.2026 | Kontrol noktası (R07 gün sonu sonrası) ve haftalık durum raporu; SNS-UI-005 |
| R07 | 12.12.2026 | KV-001, D011 envanteri, D008 taslağı, UI-006 ve D004 denetimleri; gün sonu düzeltmeleri |
| R04–R06 | 05–11.12.2026 | A1 Plus, yerel yazı tipleri, kur botu HTML, İthalat 2.0 R04 aşamaları |

12.12.2026 ertelenenler listesi (İthalat 2.0, `HM.sayi`, Libya rehberi, kapsamlı KVKK, Metricool çerez araştırması, 2027 parametre mimarisi, Farsça unvan, SEO başlık/açıklama, datePublished, sosyal profil kontrolü, yeni özellikler ve tasarım) R09 ile şu şekilde güncellendi: Metricool araştırması tamamlandı; KVKK ve parametre mimarisi taslak olarak hazırlandı (onay bekliyor); diğerleri ertelenmiş durumda.
