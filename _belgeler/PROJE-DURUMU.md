# SNS ana proje durum tablosu

> Son güncelleme: 19.12.2026 · Ana takip sürümü: **SNS-MASTER-R10** (19.12.2026) · Önceki: R09 (19.12.2026, `SNS-MASTER-R09-RAPORU.md`), R08 (12.12.2026 kontrol noktası, 19.12.2026 haftalık rapor `SNS-MASTER-R08-DURUM-RAPORU.md`) · Toplu denetim: `SNS-MASTER-R07-DENETIM-RAPORU.md` · R10 raporu: `SNS-MASTER-R10-RAPORU.md`
> Bu dosya herkese açık depodadır: müşteri adı, özel LinkedIn istatistikleri, erişim bilgisi ve kişisel bilgi içermez.
> Ayrıntılı karar kaydı: `ONERI-DEGERLENDIRME.md` · Yol haritası: `YOL-HARITASI.md` · Değişiklikler: `DEGISIKLIK-GECMISI.md` · SEO: `SEO-GEO-DURUMU.md`

**R09/R10 sabit kuralları:** A1 Plus tasarımı, logo ve renk paleti değişmez; yeni tasarım açılmaz. Geri dönüş dalları silinmez. Kod değişiklikleri ayrı dalda hazırlanır; test ve onay olmadan canlıya alınmaz. Canlı hesap motorları ve `HM.sayi` değişmez; resmen açıklanmamış değer tahmin edilmez.

## 1. Proje kalemleri

| Kod | Konu | Durum | Kanıt (commit / CI / test) | Son işlem | Sıradaki adım |
|---|---|---|---|---|---|
| SNS-D011 | 2027 parametre altyapısı | 🔄 Prototip **taslak dalda, ana dala birleştirilmeyecek (R10)**; R10 düzeltmeleri yapıldı (P-16 üç oran, sınır günleri, takvim/rakam doğrulaması, matrah reddi, teyit durumu) | Main `09c1b96`; dal `taslak/d011-parametre-deposu` `6065ec5`: 338 kontrol, Python/JS 150/150, 27 sınır günü, 23 geçersiz girdi, 0 hata; resmi 13 · teyit_bekliyor 14; envanter testi 0 hata | 19.12.2026 | ChatGPT denetimi; `teyit_bekliyor` kayıtların resmî teyidi |
| SNS-D001 | Search Console analizi ve içerik öncelikleri | 🕓 Dökümü bekleniyor; 21.12.2026 Search Console–Metricool–Cloudflare karşılaştırması planlı (R09 madde 4) | `LIBYA-YAZI-REVIZYON-ONERISI.md` §4 | 05.12.2026 | 21.12 raporu: sorgular, ülkeler, sayfalar, kaynaklar |
| SNS-D002 | Libya yazısı | ✅ Yayında (06.12.2026) | `34c7797` | 06.12.2026 | Açık kalemler `LIBYA-ACIK-MADDELER-2026-12-06.md` |
| SNS-D003 / D007 | İthalat Maliyeti 2.0 | 🕓 ChatGPT bağımsız mevzuat denetimi bekleniyor; regresyon dalı ve canlı motor korunuyor (R09 madde 8) | Plan R04 (`ad514ee`); dal `taslak/ithalat-2.0-regresyon` `a23e673` (66/66 taslak senaryo; sayı eşliği 48/48, doğru sonuç 17/48); takip ✅1 · 🟡7 · 🔎9 = 17 | 12.12.2026 | ChatGPT'nin beş araştırma dosyası ve toplu uygulama talimatı |
| SNS-D005 | Yabancıların şirket kuruluşu (EN yazı) denetimi | 🕓 Açık; LinkedIn öne çıkanlarına eklenmesi bu denetime bağlı | LinkedIn planı madde 8 (özel dosya) | 05.12.2026 | ChatGPT denetimi |
| SNS-D006 | Navlun formüllerinin bağımsız denetimi | 🕓 Kaydedildi; uygulamaya başlanmadı (R10 madde 6) | — | 19.12.2026 | ChatGPT talimatı bekleniyor |
| SNS-D004 | SEO, AEO ve GEO | 🔄 Denetim + llms.txt tamam; O-14, O-15 ertelendi; `SEO-GEO-DURUMU.md` 19.12'de güncellendi | `7e20431`; SEO alanları 119 sayfada değişmedi | 19.12.2026 | Onay sonrası başlık/açıklama, datePublished, sameAs |
| SNS-D008 / Öneri 1 | Libya ülke rehberi (TR) | ⏸ Taslak, yayında değil; yürürlük tarihleri 19.12'de yeniden kontrol edildi (değişiklik yok) | Dal `taslak/libya-rehberi` `4e78f03` | 19.12.2026 | ChatGPT denetimi olmadan yayımlanmaz; 31.12.2026 / 31.01.2027 / 31.03.2027 tarihleri izleniyor |
| SNS-KV-001 | Gizlilik ve çerez açıklamaları | 🔄 Dört dilde revize taslak hazır (R10): Metricool veri kategorileri sağlayıcı koşullarına göre (IP en çok 36 saat tanımlanabilir); depolama anahtarları koddan doğrulandı; **onay bekliyor**. Yayındaki "IP adresini saklamaz" ifadesi yanlış | `48e6b3f`; `KVKK-HAZIRLIK-R10.md` | 19.12.2026 | ChatGPT hukuki denetimi (yurt dışı aktarım, işleme şartı) → onay → ayrı dalda 4 dil |
| SNS-BOT-DUY | TÜRMOB/İSMMMO duyuru botu | 🔄 Düzeltme **taslak dalda**; R10: önceki geçerli sirkülerler korunuyor, bozuk tarih, yıl geçişi, mükerrer kayıt senaryoları test edildi | Dal `taslak/duyuru-botu-ismmmo` `d13c076`; 19 kontrol, 0 hata | 19.12.2026 | Sonuçlar onaya sunuldu → birleştirme → ilk canlı çalışma kontrolü |
| SNS-HM-GZ | Gecikme zammı aracı oran tablosu | ⚠ Canlı araçta 05.09.2018–29.12.2019 dönemindeki üç oran eksik (o dönemde %1,4 uygulanıyor, düşük hesap). Düzeltme **taslak dalda, onay bekliyor** | Dal `taslak/gecikme-zammi-oranlari` `e86a901`; oran testi 33 kontrol, 0 hata (eski sürüm 14 hata); axe 50498397855 başarılı | 19.12.2026 | Onay → yayın |
| SNS-HM-TF | Vergi borcu taksit aracı (P-17) denetimi | 🔄 Denetim tamam; %18 korunuyor; 7 metin önerisi, faiz formülü gün esası teyit bekliyor | `P17-TECIL-DENETIMI.md` | 19.12.2026 | Onay (metin); formül için ChatGPT teyidi |
| SNS-HM-KV | Kurumlar vergisi aracı 32/8 metni (P-20) | 🔄 Kanuna uygun metin **taslak dalda**; formül değişmedi (54 araç dökümü birebir) | Dal `taslak/kurumlar-vergisi-metin` `2690c6e` | 19.12.2026 | Onay → yayın |
| SNS-SOSYAL-001 | Web, LinkedIn ve Facebook düzenli bilgilendirme (yeniden başlatma) | 🔄 Durum kontrolü tamam (son Facebook 05.12, son LinkedIn 07.12; Metricool'da LinkedIn **bağlı değil**); ortak haftalık takvim (21.12.2026–17.01.2027) ve 3 taslak (Libya PTS, %18 tecil, 2027 parametreleri) **onay bekliyor**; onaysız yayın yok | Taslak belge (Claude Docs, özel); duyuru botu düzeltmesi `taslak/duyuru-botu-ismmmo` | 19.12.2026 | Serdar Bey onayı → Metricool'da zamanlama; LinkedIn'in Metricool'a bağlanması |
| SNS-UI-005 | Kur bandı güncelliği | ✅ Yayında (19.12.2026) | `dec232b`; Pages 50478067665 | 19.12.2026 | 21–23.12 bot çalışmaları izlenecek (R09 madde 9) |
| SNS-UI-001 / kur | Kur botu güncel HTML üretir | ✅ 14–18.12 bültenleri işlendi; yedek zamanlamalar eklendi | `029d751`; `bc7e674`, `6ec4585`, `0863b22`, `7e8228a` | 18.12.2026 | 21–23.12: mükerrer commit ve yanlış "güncel değil" uyarısı olmamalı |
| SNS-UI-009 | Hakkımızda profil fotoğrafı kadrajı | 🕓 Orijinal yüksek çözünürlüklü fotoğraf bekleniyor | Sitedeki görsel 360×360, zaten sıkı kırpılmış | 19.12.2026 | Fotoğraf gelince önce/sonra onaya |
| SNS-UI-001 | A1 Plus kurumsal tasarım | ✅ Yayında (11.12.2026); R09: tasarım, logo, renk paleti değişmez | `c264205`, `f4345dc`; axe temiz | 11.12.2026 | — |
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
| `yedek/2026-12-19-ui005-oncesi` | `7e8228a` | SNS-UI-005 kur bandı düzeltmesinden hemen önceki sürüm |
| `yedek/2026-12-12-r07-gunsonu-oncesi` | `c70bccb` | R07 gün sonu düzeltmelerinden hemen önceki sürüm |
| `yedek/2026-12-12-kv001-oncesi` | `ad514ee` | Gizlilik metni düzeltmesinden önceki sürüm |
| `yedek/2026-12-11-ui008-oncesi` | `6379814` | Yerel yazı tiplerinden hemen önceki sürüm |
| `yedek/2026-12-11-a1plus-oncesi` | `e9a06b4` | A1 Plus yayınından hemen önceki canlı sürüm |
| `yedek/2026-12-06-yayin-oncesi` | `01f5fa6` | R05 öncesi |
| `yedek/2026-12-06-ui001-oncesi` | `557be4b` | SNS-UI-001 başlangıcı öncesi |

Taslak dallar (canlıda değil): `taslak/d011-parametre-deposu`, `taslak/duyuru-botu-ismmmo`, `taslak/gecikme-zammi-oranlari`, `taslak/kurumlar-vergisi-metin`, `taslak/libya-rehberi`, `taslak/ithalat-2.0-regresyon`. Eski deneme dalı `deneme/ui008-ipucu` korunuyor.

## 6. Sürüm geçmişi (özet)

| Sürüm | Tarih | Özet |
|---|---|---|
| R10 | 19.12.2026 | ChatGPT 25 numaralı paketi inceledi; D011 depo düzeltmeleri; gecikme zammı aracında 3 eksik oran (taslak düzeltme); duyuru botu hata senaryoları; P-17 denetimi; P-20 metni; KVKK dört dil taslağı; D006 = navlun formülleri denetimi |
| R09 | 19.12.2026 | D011 önceliği; P-15/P-20; envanter testi ve parametre deposu prototipi; duyuru botu araştırması; Libya tarih kontrolü; Metricool çerez araştırması ve KVKK taslakları; belge temizliği |
| R08 | 12.12 / 19.12.2026 | Kontrol noktası (R07 gün sonu sonrası) ve haftalık durum raporu; SNS-UI-005 |
| R07 | 12.12.2026 | KV-001, D011 envanteri, D008 taslağı, UI-006 ve D004 denetimleri; gün sonu düzeltmeleri |
| R04–R06 | 05–11.12.2026 | A1 Plus, yerel yazı tipleri, kur botu HTML, İthalat 2.0 R04 aşamaları |

12.12.2026 ertelenenler listesi (İthalat 2.0, `HM.sayi`, Libya rehberi, kapsamlı KVKK, Metricool çerez araştırması, 2027 parametre mimarisi, Farsça unvan, SEO başlık/açıklama, datePublished, sosyal profil kontrolü, yeni özellikler ve tasarım) R09 ile şu şekilde güncellendi: Metricool araştırması tamamlandı; KVKK ve parametre mimarisi taslak olarak hazırlandı (onay bekliyor); diğerleri ertelenmiş durumda.
