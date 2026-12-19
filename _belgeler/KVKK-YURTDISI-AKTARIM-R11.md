# KVKK md. 9 · Sitede yurt dışına kişisel veri aktarımı ve hukuki dayanak seçenekleri (R11 madde 6)

> Tarih: 19.12.2026 · Durum: **değerlendirme belgesi; hukuki görüş değildir.** Karar Serdar Bey'in; gerekirse bir KVKK hukukçusuyla teyit edilmelidir. Yayındaki metinler değişmedi.
> İlgili: `KVKK-HAZIRLIK-R10.md` (dört dil metin taslağı; Metricool'un 36 saatlik IP saklama bilgisi R11'de ChatGPT tarafından teyit edildi).

## 1. Mevzuat çerçevesi (kontrol: 19.12.2026)

- **Kanun:** 6698 sayılı KVKK md. 9, 7499 sayılı Kanunla (RG 12.03.2024 / 32487) yeniden düzenlendi.
  - Kaynakların çoğu yürürlük tarihini 1 Haziran 2024 olarak veriyor.
  - Bir kaynak 1 Eylül 2024'ü anıyor. Bu tarih, eski açık rıza dayanağı için geçiş süresiyle ilgili olabilir. **Yayından önce RG metninden teyit edilmeli.**
- **Yönetmelik:** Kişisel Verilerin Yurt Dışına Aktarılmasına İlişkin Usul ve Esaslar Hakkında Yönetmelik, RG 10.07.2024 / 32598.
- **Kademeli düzen:**
  1. **Yeterlilik kararı (md. 9/1):** Kurulun ülke, sektör veya uluslararası kuruluş için verdiği karar. İkincil kaynaklara göre Kasım 2026 itibarıyla ilan edilmiş bir yeterlilik kararı yok; AB ülkeleri için de yok. Kurumun "Yurt Dışına Aktarım" sayfasından teyit edilmeli.
  2. **Uygun güvenceler (md. 9/4):** Kurulun ilan ettiği **standart sözleşme** (metin değiştirilmeden, tarafların yetkililerince imzalanır, **imzaların tamamlanmasından itibaren 5 iş günü içinde Kuruma bildirilir**), bağlayıcı şirket kuralları veya taahhütname.
  3. **Arızi aktarım (md. 9/6):** Açık rıza ve benzeri sınırlı hâller. Kaynaklar, **süreklilik arz eden aktarımlarda** bu yolun kullanılamayacağını vurguluyor.
- **Yaptırım:** Standart sözleşme bildirimi yapılmazsa ayrı idari para cezası öngörülüyor (md. 18; tutar yıllık güncellenir, burada yazılmadı).

## 2. Sitede yurt dışına veri gidebilen hizmetler

| Hizmet | Ne gidiyor | Nereye (sağlayıcı beyanı) | Ziyaretçi için zorunlu mu | Not |
|---|---|---|---|---|
| Metricool (ölçüm) | IP (en çok 36 saat tanımlanabilir), sayfa adresi, yönlendiren, pencere boyutu | Metricool Software S.L. (İspanya); AWS EMEA (Lüksemburg), STR (İspanya) | Her sayfa yüklemesinde (büro cihazları hariç) | Sürekli aktarım |
| Cloudflare Web Analytics (ölçüm) | IP ve tarayıcı bağlantı verisi, sayfa adresi | Cloudflare, Inc. (ABD) | Her sayfa yüklemesinde | Sürekli aktarım; ayrıntı sağlayıcı koşullarından ayrıca çıkarılmalı |
| GitHub Pages (barındırma) | IP ve bağlantı kayıtları | GitHub, Inc. (ABD) | Siteye her erişimde | Barındırma zorunlu altyapı |
| Google Haritalar (iletişim haritası) | IP, tarayıcı bilgisi; Google çerezleri olabilir | Google (ABD) | Harita bulunan sayfalarda | Gömülü harita yerine bağlantı kullanılırsa kalkar |
| Microsoft Forms (okuyucu sorusu) | Kullanıcının yazdığı soru metni ve bağlantı verisi | Microsoft | Yalnız formu açan kullanıcı | Form Microsoft'un sitesinde açılır |

## 3. Seçenekler (karar Serdar Bey'in)

| Seçenek | Ne yapılır | Artı | Eksi |
|---|---|---|---|
| A. Standart sözleşme | Her sağlayıcıyla Kurulun standart sözleşmesi (veri sorumlusu → veri işleyen modülü) imzalanır; 5 iş günü içinde Kuruma bildirilir | Kanunun öngördüğü ana yol | Büyük sağlayıcıların Türkçe standart sözleşmeyi imzalayıp imzalamadığı belirsiz; sağlayıcı bazında araştırma gerekir |
| B. Aktarımı azaltmak (teknik) | Gömülü Google Haritası yerine "Haritada aç" bağlantısı; iki ölçüm aracından birinin kaldırılması; ölçümü yurt içi/ sunucu taraflı bir araca taşımak | Aktarım kapsamı daralır; metin sadeleşir | Ölçüm verisi azalır; tasarım/teknik değişiklik onayı gerekir |
| C. A + B | Zorunlu altyapı (barındırma) için A, isteğe bağlı hizmetler için B | Risk ve iş yükü dengesi | İki ayrı iş |
| D. Açık rıza (arızi) | Ziyaretçiden onay almak | — | Sürekli aktarımlar için uygun yol olarak görülmüyor; önerilmez |

**Claude'un teknik önerisi** (hukuki değil):
- Önce **B** maddesinden "gömülü harita yerine bağlantı" ve "tek ölçüm aracı" değerlendirilsin.
- Kalan sürekli aktarımlar için **A** maddesindeki standart sözleşme imkânı sağlayıcı bazında araştırılsın:
  - Metricool İspanya merkezli ve AB GDPR kapsamında;
  - GitHub, Cloudflare ve Microsoft ABD merkezli.
- Sonuç KVKK metnindeki "yurt dışına aktarım" paragrafına işlenir.

## 4. KVKK metnine eklenecek paragraf (taslak; seçenek kesinleşince doldurulacak)

> **Yurt dışına aktarım.** Yukarıda sayılan hizmetler nedeniyle IP adresi gibi bağlantı verileri yurt dışındaki hizmet sağlayıcılara aktarılabilir: [sağlayıcılar ve ülkeler]. Bu aktarımlar 6698 sayılı Kanunun 9 uncu maddesi uyarınca [yeterlilik kararı / Kurulca ilan edilen standart sözleşme / …] dayanağıyla yapılmaktadır.

Köşeli parantezler karar verilmeden doldurulmayacak.

## 5. Kaynaklar (ikincil; asıl metinler yayından önce RG'den teyit edilecek)

- Yönetmelik yürürlüğü ve standart sözleşme imza şartı: vergidegundem.com sirküler 132438
- Standart sözleşme, 5 iş günü bildirim, yeterlilik kararı durumu: klang.ai, kanberlaw.com, msrhukuk.com, mertcanturan.av.tr (Aralık 2026)
- Metricool veri kategorileri ve 36 saat: metricool.com/legal-terms (Website Tracker bölümü)
