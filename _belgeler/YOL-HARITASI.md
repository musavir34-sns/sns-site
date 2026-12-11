# Yol haritası

Son güncelleme: 11.12.2026. Durum işaretleri: ✅ tamamlandı · 🔄 sürüyor · ⏳ sırada · 🕓 girdi/onay bekliyor · ⏸ ertelendi · ✖ önerilmiyor

## 1. Temel altyapı ✅
- ✅ Statik site, GitHub Pages, ayrı adresli bölüm sayfaları, site haritası (`lastmod`), robots.txt (arama ve yapay zekâ botlarına açık), llms.txt
- ✅ Search Console, Bing Webmaster, Yandex doğrulaması; IndexNow
- ✅ Yapılandırılmış veri: AccountingService, Person, Article, FAQPage, WebApplication, BreadcrumbList
- ✅ TR / EN / AR / FA dil bölümleri ve hreflang
- ✅ Erişilebilirlik (axe testi CI'da), çerezsiz ölçüm, `?sayma=1` büro istisnası
- ✅ Hesaplama Merkezi (35+ araç, kategoriler, PWA/çevrimdışı), aylık bülten arşivi ve PDF, Hakkımızda anlatısı (05.12.2026)
- ✅ Proje belgeleri (`_belgeler/`), formül/kaynak dökümü otomatik

## 2. Sırada ⏳ (öncelik sırasıyla)
1. ✅ **Eksik formül/kaynak tamamlama** (05.12.2026): Commercial Invoice/Packing List, Incoterms, Kâr marjı, 12 aylık nakit akış kaynak listeleri; Türkiye'de iş kurma maliyetine 4 dilde formül bölümü. Tüm araçlarda formül ve kaynak var.
2. ⏳ **EN / AR / FA "About" sayfaları**: Türkçe Hakkımızda anlatısıyla eşitleme (AR/FA anadil kontrolü sonrası yayın).
3. ⏳ **İlk isimsiz vaka analizi**: Irak'ta medya merkezi projesi — ihracat yapısı ve finansal kontrol (yöntem ayrıntısı verilmeden).
4. ⏳ **Yazı ↔ araç çapraz bağlantıları**: her yazıda ilgili araç, her araçta ilgili yazı.
5. ⏳ **Ülke sayfaları**: önce Libya, sonra Katar ve Irak (TR/EN/AR); yalnızca gerçek deneyime dayalı; yerel mevzuat bölümleri "yerel meslek mensubuyla teyit" uyarılı.
   - ✅ 06.12.2026: Libya yazısı (TR) SNS-D002 R02–R04 revizyonuyla yayımlandı (`/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/`). Sırada: Search Console URL denetimi (Serdar Bey), LinkedIn duyurusu (onaya sunuldu), EN/AR sürümler, `/uluslararasi-ticaret/libya/` ülke rehberi, PTS kontrol kutusu (yalnız doğrulanmış ölçütlerle). Açık mevzuat araştırmaları: `LIBYA-ACIK-MADDELER-2026-12-06.md` §9
   - 🔄 11.12.2026: `/uluslararasi-ticaret/libya/` adresi onaylandı (SNS-MASTER-R04); ortak ülke rehberi mimarisi ve şablonu hazır (`ULKE-REHBERI-MIMARISI.md`, `kaynak/ulke/`). İçerik ChatGPT kaynak denetiminden sonra; TR → EN/AR; ardından Katar ve Irak.
6. ⏳ **Araç SSS'leri**: en çok kullanılan 8–10 araca kısa SSS (FAQPage).

7. ⏳ **Meta açıklamaların kısaltılması** (≤ 160 karakter) — SITE-ENVANTERI.md listesine göre; önce Hesaplama Merkezi ve yabancı dil sayfaları.
8. ⏳ **KVKK sayfasına H1**; **çerez politikasında tarayıcı belleği (localStorage) ifadesinin** işlevsel kullanımı kapsayacak şekilde düzeltilmesi (Serdar Bey onayıyla, yasal metin).
9. ⏳ **Bağımsız denetim (ChatGPT)**: HESAPLAMA-TESTLERI.md üzerinden araç sonuçlarının doğrulanması; bulgular ONERI-DEGERLENDIRME.md'ye.
10. ✅ `kaynak/` ve `araclar/` klasörleri yayından çıkarıldı (`_config.yml`, 05.12.2026).
11. ✅ Değer artış aracında 2027 istisnası "tahmini 190.000 TL" olarak işaretlendi (05.12.2026).


## 2a. Yeni araç planı (ChatGPT listesinden, 05.12.2026'da Serdar Bey onayıyla; mevcut olanlar çıkarıldı)
Her araç: formül + mevzuat kaynağı + örnek veri + masaüstü/telefon testi + katalog; HESAPLAMA-TESTLERI.md yenilenir.
- **Paket 1 · Finansman** ✅ (05.12.2026): Leasing mi kredi mi? · Faktoring maliyeti · Çek ve senet iskontosu / yıl sonu reeskont · Başa baş noktası
- **Paket 2 · Finans** ✅ (05.12.2026): İşletme sermayesi ihtiyacı · Mevduat net getirisi (stopaj) · Reel faiz · Yatırım geri dönüş süresi (NBD, İVO) · Bugünkü ve gelecekteki değer · Kur farkı (dövizli borç/alacak, VUK 280) · Kredi erken kapama
- **Paket 3 · Vergi** ✅ (05.12.2026): Kurumlar vergisi (indirimli oranlar, asgari kurumlar vergisi ve mahsup tek araçta; ayrı AKV aracı gerçek vergi yükü aracıyla mükerrer olacağından açılmadı) · Gecikme zammı, gecikme faizi ve pişmanlık zammı (tarih bazlı) · Serbest meslek makbuzu · Tapu harcı · Finansman gider kısıtlaması · Örtülü sermaye · Hizmet ihracatı kazanç indirimi · Binek araç gider kısıtlaması · Ecrimisil ertelendi (bkz. bölüm 5)
- **Paket 4 · Personel** ⏳: İşveren toplam personel maliyeti (teşvikli) · 12 aylık net maaş tablosu · Fazla mesai · SGK teşvik karşılaştırması · Yemek ve yol yardımı · İşe iade tazminatı
- **Paket 5 · Dış ticaret** ⏳: İhracat satış fiyatı ve kârlılık analizi · İhracat KDV iadesi tahmini · Akreditif maliyeti · İhracat finansmanı (reeskont kredisi / ticari kredi) · Demuraj ve detention
- Listede olup sitede zaten bulunanlar: nakit akış, şirket değerleme, finansal oran, şahıs/limited, kâr dağıtımı, kira, değer artış, amortisman (azalan bakiyeler dahil), vergi borcu taksitlendirme, yıllık izin (kullanılmayan izin ücreti dahil), işsizlik maaşı, huzur hakkı, şirketten para çekme (huzur hakkı–temettü), ithalat maliyeti, yurt dışı ödeme stopajı ve gross-up, hava kargo desi (packing list), proje kârlılığı, ÇVÖA, finansal sağlık, şirketim ne kadar eder, araç al/kirala, iş kurma maliyeti, gerçek vergi yükü.

- **SNS Döviz Merkezi** 🔭 (gelecek; şu aşamada geliştirilmeyecek · SNS-UI-001-R05, 06.12.2026): tarihsel TCMB kurları · döviz hesaplayıcı · kur grafikleri · uluslararası pariteler · tarihe göre kur sorgulama · hedef ülkelerin resmî döviz verileri (LYD: Libya Merkez Bankası, IQD: Irak Merkez Bankası PDF bülteni, EGP: Mısır Merkez Bankası). İlkeler: TCMB dışı kurlar TCMB etiketiyle gösterilmez; Libya resmî kuru ile paralel piyasa kuru karıştırılmaz; her değer kaynak ve yayın tarihiyle; hesaplanmış çapraz kurlar açıkça "hesaplanmış" diye işaretlenir. Altyapı: `kurlar.json` önceki bülten alanı (`ozellik/ui-001-a1plus` dalında).

## 3. Girdi veya onay bekleyen 🕓
- 🕓 Profesyonel portre fotoğrafı; plaket ve belgelerin net fotoğrafları (Hakkımızda "Belgeler").
- 🕓 Aylık bülten zamanlanmış görevinin metninde adres (49/1 İç Kapı No: 2) ve e-posta düzeltmesi; onaydan sonra bültenin siteye eklenmesi adımı.
- 🕓 Araç kullanımı, PDF indirme, WhatsApp/telefon tıklaması için çerezsiz olay sayaçları (öneri sunuldu).
- 🕓 Google Search Console sorgu raporlarının aylık incelenmesi (Serdar Bey'in girişi gerekiyor).
- 🕓 Google İşletme Profili doğrulaması; Apple İşletme konum incelemesi.

## 4. Dönemsel bakım
- Ocak ve Temmuz: yıllık parametreler (gelir vergisi tarifesi, asgari ücret, SGK taban/tavan, kıdem tavanı, maktu tutarlar, binek oto sınırları) — zamanlanmış kontrol görevi var.
- Her ayın başı: aylık bülten taslağı (zamanlanmış görev) → onay → site + PDF.
- Ocak 2027: Aralık 2026 Yİ-ÜFE ile değer artış aracı; 2027 tarifesi yayımlanınca tüm araçlar.
- Her hafta: TÜRMOB/İSMMMO mevzuat taraması raporu (zamanlanmış görev).

## 5. Ertelenen veya önerilmeyen (gerekçeli)
- ⏸ **Ecrimisil hesaplama**: tutar idarenin/mahkemenin emsal kira tespitine ve Hazine taşınmazlarında yönetmelik katsayılarına bağlı; kullanıcının girebileceği güvenilir bir formül yok, yanlış güven verme riski yüksek. Talep gelirse rehber yazı olarak ele alınacak.
- ⏸ **Sitede yapay zekâ asistanı**: verdiği cevaplar mesleki sorumluluk doğurur; içerik kütüphanesi olgunlaşınca yeniden değerlendirilecek.
- ✖ **Google Analytics 4**: çerez onayı ve KVKK yurt dışı aktarım açık rızası gerektirir; çerezsiz ölçüm bu ölçekte yeterli.
- ✖ **Ülke kodlu Arapça hreflang (ar-LY, ar-QA, ar-IQ)**: ayrı içerik olmadıkça gereksiz; tek `ar` yeterli.
- ⏸ **Tarihsel veri merkezi (CSV/JSON indirme)**: değerli, ancak önce mevcut araçların kaynak eksikleri kapanmalı.
- ✅ **A1 Plus kurumsal tasarım** yayında (11.12.2026, SNS-UI-001). Karanlık mod 🔭 sonraki aşama.
- ✅ **Kur botu güncel HTML** (11.12.2026): JavaScript çalıştırmayan arama motorları ve yapay zekâ sistemleri de güncel TCMB kurunu okur.
- 🔄 **İthalat Maliyeti 2.0**: adım 1 (tutarların URL'den kaldırılması) yayında (11.12.2026); adım 2 ve sonrası ChatGPT mevzuat denetimine bağlı.
