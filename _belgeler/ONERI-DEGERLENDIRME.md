# Öneri değerlendirme ve karar defteri

ChatGPT (veya başka kaynak) önerileri burada kayda geçer. Değerlendirmeyi Claude teknik açıdan yapar, kararı Serdar Saraç verir.

## Şablon

```
### Ö-AAAAAAGG-NN · <kısa başlık>
- Kaynak: ChatGPT / diğer · tarih
- Öneri: <ne öneriliyor>
- Mevcut durum: <sitede bugün ne var; ilgili dosya/adres>
- Uyumluluk: <statik yapı, dil bölümleri, TÜRMOB kuralları, KVKK, erişilebilirlik ile uyumlu mu>
- Risk: <neyi bozabilir, geri alınabilir mi>
- İş yükü: küçük / orta / büyük
- Claude görüşü: Uygula · Değiştirerek uygula · Ertele · Önerilmez — <gerekçe>
- Alternatif(ler): <varsa, gerekçesiyle>
- Karar (Serdar Saraç): <karar> · <tarih>
- Uygulama: <commit / yol haritası maddesi>
```

## Karar defteri

### Ö-20261204-01 · "Dijital görünürlük, SEO ve yapay zekâ stratejisi" raporu (ChatGPT, 04.12.2026)
- **Uygulanmış durumda** (raporun yazıldığı sırada sitede zaten vardı veya o gün tamamlandı): robots.txt yapay zekâ botlarına açık; site haritası; IndexNow; Search Console/Bing/Yandex; Schema (AccountingService, Person, FAQPage, WebApplication, BreadcrumbList); llms.txt; TR/EN/AR/FA + hreflang; araçlarda yazar ve güncelleme tarihi; ÇVÖA ülke rehberi; Libya akreditif yazısı; aylık bülten.
- **Uygula**: mesleki yazar profili (Hakkımızda, 05.12.2026'da yayında); isimsiz vaka analizleri; ülke sayfaları (önce Libya); makale standardı (kısa cevap, tablo, kaynak, kontrol tarihi — mevcut yazılarla büyük ölçüde uyumlu).
- **Değiştirerek uygula**: "Veri merkezi" → önce araçların kaynak eksikleri, sonra indirilebilir tablolar.
- **Önerilmez**: GA4 (çerez/KVKK), ülke kodlu Arapça hreflang (ayrı içerik yok), şimdilik site içi yapay zekâ asistanı (mesleki sorumluluk).
- **Not**: rapordaki Arapça arama ifadeleri tablosu PDF'te bozuk; kullanılmadan önce anadil kontrolü gerekir. Rapordaki puanlar ölçüm değil, tahmindir.
- Karar (Serdar Saraç): yol haritasına alındı · 05.12.2026

### Ö-20261205-01 · ChatGPT ilk değerlendirmesi: denetim başlıkları, 6 aşamalı yol haritası, ek dosya talebi (05.12.2026)
- **Öneri**: 10 denetim başlığı (uluslararası proje kârlılığı–AKV, ÇVÖA ülke doğrulaması, 2027 tahmini/kesin tutar ayrımı, KDV tevkifatı, kâr dağıtımı, kredi/BSMV/KKDF, amortisman, değerleme çarpanları, finansal sağlık puanı, iş kurma kaynakları); 6 aşamalı yol haritası; 6 ek dosya.
- **Mevcut durum**: Yanıtta henüz somut bulgu (hatalı formül/oran) yok; başlıklar denetim planıdır.
- **Claude görüşü**: Uygula.
  - Denetim başlıkları mevcut yol haritasıyla uyumlu; ChatGPT'nin aşamaları bizim §2–§4 ile örtüşüyor (Aşama 1 = bağımsız doğrulama, 2–3 = SEO/GEO ve ülke sayfaları, 5 = vaka analizleri/rehberler, 6 = ölçüm).
  - "2027 tahmini tutarlar" başlığı kontrol edildi: 2027 tutarı kesinmiş gibi kullanılan tek yer değer artış aracıydı (191.745 TL). GVK md. 123/2 (%5'i aşmayan kesirler dikkate alınmaz) ve geçmiş yılların ilan edilen tutarları (2025: 120.000, 2026: 150.000) dikkate alınarak araçta **tahmini 190.000 TL** olarak işaretlendi; kesin tutar tebliğle güncellenecek.
  - İstenen dosyalar üretildi: 3 → SITE-ENVANTERI.md (otomatik), 4 → SEO-GEO-DURUMU.md, 5 → DEGISIKLIK-GECMISI.md, 6 → YOL-HARITASI.md, 7 → HESAPLAMA-TESTLERI.md (çalışan koddan alınmış örnek sonuçlar; ChatGPT'nin "formül doğru yazılsa da kod yanlış hesaplayabilir" uyarısı yerinde). 8 numaralı denetim dosyasını ChatGPT hazırlayacak.
- **Bu çalışmada Claude'un kendi tespitleri**: (1) `kaynak/` ve `araclar/` klasörleri canlı sitede erişilebilir durumdaydı → `_config.yml` ile yayından çıkarıldı; (2) 60'tan fazla sayfada meta açıklama 165 karakteri aşıyor; (3) KVKK sayfasında H1 yok; (4) çerez politikası "cihaza bilgi kaydetmez" diyor, oysa site işlevsel amaçla tarayıcı belleği (localStorage) kullanıyor (taslak kaydetme, uygulama bandı, `?sayma=1`) → metin hukuki açıdan gözden geçirilmeli.
- **Sonraki adım**: ChatGPT, HESAPLAMA-TESTLERI.md'deki her sonucu bağımsız hesaplayıp yalnızca farkları, kaynak bağlantısıyla bildirecek.
- Karar (Serdar Saraç): bekleniyor

### Ö-20261205-02 · Bağımsız mevzuat denetimi: mevduat stopajı (ChatGPT, 05.12.2026)
- Kaynak: ChatGPT · 05.12.2026 (GİB konsolide 2006/10731 metni, 10680 duyurusu, geçici 67 rehberi)
- Öneri: Kaynaklara 2006/10731 BKK, 10041, 10680 ve 7332 sayılı kararları ekle; geçici 67/4 atfını belirt; açılış/vade yenileme tarihini dikkate al; geçici 67'nin 31.12.2030'a uzatıldığını yaz ama oranların sabit kalacağını söyleme; döviz için 7332'yi ekle
- Mevcut durum: `/hesaplama-merkezi/mevduat-net-getiri/` "oranlar 31.12.2026'ya kadar geçerli, sonraki kararla uzatıldı" diyordu
- Claude doğrulaması: 10041 (RG 09.07.2025) 2006/10731'in 1. maddesindeki oranları doğrudan değiştirmiştir; 10680 (RG 11.12.2025) geçici 67'nin süresini 31.12.2030'a uzatmıştır. 11444 sayılı Karar (RG 20.06.2026) yalnızca BKK geçici 4. maddesini (devlet tahvili, hazine bonosu, kira sertifikası %0) 31.12.2026'ya uzatır; bazı ikincil kaynaklar bunu TL mevduata da bağlamış, TÜRMOB sirküleri ve karar metni bunu desteklemiyor. Sitedeki "31.12.2026" ifadesi bu karışıklıktan kaynaklanan hataydı. Enflasyona bağlı değişken faizli >1 yıl %0 oranı da doğrulandı. Not: Denetim, oran tarihçesindeki 10154 ve 10706 kararlarını anmıyor; bunlar mevduat oranlarını değil geçici madde sürelerini ilgilendirdiği için araca eklenmedi.
- Claude görüşü: Uygula (7 notun tamamı)
- Karar (Serdar Saraç): denetimi uygulamak üzere iletti · 05.12.2026
- Ek kontrol (ChatGPT, 05.12.2026): 10154 ve 10706 sayılı kararların araca eklenmemesi uygun bulundu; 11444 sayılı Karar (RG 20.06.2026) da incelendi, süre uzatımı standart mevduat hesabının kapsamı dışında. Mevcut kaynak yapısı korunur, araçta ilave değişiklik yok.
- İleriye not: Devlet tahvili, Hazine bonosu veya kira sertifikası net getiri aracı geliştirilirse 2006/10731 BKK geçici 4. madde ile 10706 ve 11444 sayılı kararlar yeniden değerlendirilecek.
- Uygulama: mevduat aracı kaynakları ve uyarı metni yenilendi, "TL, enflasyona bağlı değişken faizli" hesap türü eklendi (1 yıldan uzun vadede %0); HESAPLAMA-KAYNAKLARI otomatik güncellendi

### Ö-20261205-03 · Search Console ilk analizi ve 8 öncelik (ChatGPT, 05.12.2026)
- Kaynak: ChatGPT · 05.12.2026 (266 gösterim, 12 tıklama, %4,51 TO, ort. konum 31,49)
- Öneri: Libya bilgi merkezi; CBM/hacimsel/konteyner bütünleştirme; ithalat içeriği; FOB/CFR/CIF örnekleri; yabancılara şirket kuruluşu çok dilli; medya/sinema/kooperatif içerikleri; iç bağlantılar; Metricool localhost ve test trafiği
- Mevcut durum ve değerlendirme: `_belgeler/GELISTIRME-PLANI-2026-12.md`
- Claude görüşü: 8 ve 7 hemen uygula; 4 ve 2 değiştirerek (yeni URL/araç açmadan); 3, 5 mevcut URL'lerde uygula; 1 tek yeni URL ile, kapsam daraltılarak; 6 aylık takvimle. Tespit: localhost trafiğinin olası kaynağı her push'ta çalışan erişilebilirlik testi (ölçüm kodunda alan adı kontrolü yok)
- ChatGPT bağımsız değerlendirmesi (05.12.2026): koşullu genel onay. Ölçüm temizliği uygulamaya hazır (localhost, test ve canlıya yönelik otomatik testlerde analitik kapalı; gerçek ziyaretçi ölçümü sürsün; geçmiş istatistik silinmesin). İç bağlantılar çift yönlü onay. Incoterms FOB/CFR/CIF örnekleri, ithalat örnek ve SSS onay; navlun araçları veri aktarımı için önce teknik tasarım; uzun vadede packing list, CBM, taşıma, FOB/CIF, ithalat ve kârlılık araçlarının bütünleşmesi; ticari veriler analitik sistemlere gönderilmez. Libya merkezi `/uluslararasi-ticaret/libya/` onay: TR, EN, AR planlanır; mimari Katar, Irak, İran, Mısır için yeniden kullanılabilir; Libya mevzuatı yayından önce bağımsız kaynak denetiminden geçer. Şirket kuruluşu rehberleri mevcut adreslerde güncellenir, çeviri terminolojisi denetlenir. Ayda bir uzmanlık yazısı: medya, sinema, kooperatif, denizcilik, uluslararası projeler. Her geliştirme ayrı değişiklik kaydı ve test sonucuyla belgelenir.
- ChatGPT plan denetimi (05.12.2026, revizyonlarla genel onay önerisi): (1) Playwright testlerinde analitik istekleri ayrıca engellensin; (2) bağlantılar sayfala.py'den merkezi, dil uyumu ve hedef adresleri test edilsin; (3) ayrı FOB/CIF yazısı şimdilik açılmasın, Search Console verisine göre yeniden değerlendirilsin; (4) navlun araçları arası aktarımda sessionStorage, ticari veri URL'ye ve analitiğe gitmesin; (5) ithalat aracının hesap mantığı da bağımsız denetlensin; (6) Libya EN/AR için bir ay bekleme yerine kaynak ve dil doğrulaması esas; (7) Katar, Irak, İran, Mısır için ortak ülke sayfası mimarisi; (8) şirket kuruluşu rehberleri dört dilde mevcut URL'lerde; (9) ayda bir uzmanlık yazısı; (10) aylık yapay zekâ görünürlük ölçümü. ChatGPT bağımsız çalışmaları: SNS-D001 Search Console dökümü, D002 Libya mevzuatı/PTS/akreditif/İBKB, D003 ithalat mevzuatı/KKDF/damga/ticaret politikası önlemleri, D005 yabancıların şirket kuruluşu, D006 navlun ve hacimsel ağırlık formülleri, D007 ithalat maliyeti hesap doğruluğu. Denetimi bitmeyen mevzuat ve formül bilgisi kesin doğrulanmış gibi yayımlanmaz.
- Claude değerlendirmesi: 10 revizyonun tamamı uyumlu ve kabul. (1) uygulandı. (4) sessionStorage sekme kapanınca silinir, sunucuya gitmez; ölçüm kodu sayfa adresini (URL) gördüğü için ticari veri URL parametresine konmaz. (10) Sabit soru seti ile ChatGPT, Claude, Gemini, Perplexity ve Google yapay zekâ özetlerinde SNS'nin anılıp anılmadığı ve hangi sayfanın kaynak gösterildiği aylık tabloya işlenir; soru seti ortak hazırlanır.
- SNS-D001 ve SNS-D002 (ChatGPT, 05.12.2026): Search Console dökümü (Markdown dosyası mesaja eklenmedi, bekleniyor); İngilizce ihracat teşvikleri yazısı önceliğe eklendi. Libya ön kaynak denetimi: 428/2026 (20.08), 449/2026 (06.09), 465/2026 (13.09), PTS aşamaları, TCMB İhracat Genelgesi Ek-3 (%50 serbesti) ve md. 8/4–8/5. Claude karşılaştırması ve revizyon önerisi: `_belgeler/LIBYA-YAZI-REVIZYON-ONERISI.md` (önemli düzeltme: yazıdaki "Türkiye tarafında kurallar değişmez" ifadesi Libya'nın Ek-3'te olması nedeniyle eksik; LTFU portalında üç kararın yürürlüğü 31.10.2026 görünüyor; 750.000 USD ölçütü teyit edilemedi)
- SNS-D002-R01 (ChatGPT, 05.12.2026): revizyon yaklaşımı uygun. Ek-3 bağımsız doğrulandı; %35 matrahı İBKB/DAB'a bağlanan bedel, 31.01.2027, geçici md. 4 yayından önce resmî nüshadan kontrol (Claude 05.12.2026'da TCMB'nin yayımladığı güncel metinde 31/01/2027 ve HMB 30.07.2026/4922313 dipnotunu gördü); 100.000 USD iki senaryo (17.500 / 35.000 USD); 449 yürürlüğü için "Eylül sonu–Ekim" ifadesi de kullanılmasın, karar tarihi ve teyit bekleyen yürürlük ayrı yazılsın; 750.000 USD ve md. 8/4–8/5 açık; CoI/CoC SNS-D002 kapsamına alındı. İBKB/ihracat bedeli aracı: tüm ülkeler, ülke istisnaları, işlem tarihi, ihracat türü, satış oranı, terkin ve mahsup; tarih bazlı merkezi parametre; dört dil.
- SNS-D003 + SNS-D007 hazırlığı (05.12.2026): ithalat maliyeti aracının tam dökümü `_belgeler/ITHALAT-MALIYETI-DENETIM.md` olarak ChatGPT'ye verildi; 5 senaryo Playwright ve bağımsız Python hesabıyla birebir; 12 bilinen eksiklik listelendi. Denetim sonucu gelene kadar araçta değişiklik yok.
- Uygulama: revize yazı önizleme PDF'iyle Serdar Bey'e sunuldu, "yayınla" onayıyla 05.12.2026'da yayımlandı (taslak dal: `taslak/libya-revizyon-2026-12`).
- Karar (Serdar Saraç): öneri 8 (ölçüm temizliği) beklemeden uygulansın · 05.12.2026; diğerleri için nihai onay bekleniyor
- Uygulama: öneri 8 uygulandı (sayfala.py ölçüm koşulu; commit fff5498; test: localhost'ta ve otomasyon tarayıcısında istek yok, snsdanismanlik.com.tr + normal tarayıcıda Cloudflare ve Metricool istekleri gidiyor; CI başarılı); revizyon 1: Playwright betiklerinde analitik istek engeli. öneri 4 uygulandı (incoterms örnek ve SSS, 05.12.2026); öneri 7 uygulandı (Serdar Bey onayı 05.12.2026): yazı ↔ araç bağlantı tablosu, 21 yazı ve 24 araç kutusu, kırık bağlantı ve dil testi temiz. Metricool API ile görüldü: markanın web bağlantısı `http://localhost` olarak tanımlıydı; Serdar Bey 05.12.2026'da panelden `snsdanismanlik.com.tr` olarak düzeltti, API ile doğrulandı (izleme hash'i değişmedi, sitedeki kodla aynı)

### SNS-LI-001 · LinkedIn profil geliştirme projesi (ChatGPT, 05.12.2026)
- Kaynak: ChatGPT proje tanımı · 05.12.2026
- Kapsam: kişisel LinkedIn profili denetimi, başlık, Hakkında (TR/EN), deneyim, öne çıkanlar, kapak, İngilizce profil, SEO uyumu, eski paylaşımlar, kurumsal sayfa, 90 günlük takvim
- Durum: Claude salt okuma denetimi yaptı (LinkedIn'de değişiklik yok); plan `11-LINKEDIN-GELISTIRME-PLANI.md` ve kapak taslağı Serdar Bey'e iletildi. Kişisel iletişim bilgisi içerdiği için plan bu herkese açık depoya konmadı.
- Başlıca bulgular: eğitim yılı (1999 → 1998), deneyim unvan/tarih uyumsuzlukları (site biyografisine göre), Hizmetler metnindeki "SMMM unvanıyla 20 yılı aşkın" ifadesi, iletişimde eski işveren e-postası, kurumsal sayfa yok, 17 gönderiden 9'unda güncelleme/teyit ihtiyacı. Claude görüşü: başlıkta "CFO" ve "Maritime" kullanılmasın (taşınmamış unvan, abartılı kapsam).
- Serdar Bey kararları (05.12.2026): SNS başlangıcı Mart 2024; Öner kaydı eklenmez (tarih bilinmiyor); PwC "Şirketlerde İç Kontrol ve İç Denetim Fonksiyonu" eklenir; başlık Claude'a bırakıldı; mevcut kapak kalır; kurumsal sayfa şimdilik açılmaz; iletişim e-postasını kendisi değiştirecek.
- SNS-LI-001-R01 (ChatGPT, 05.12.2026): plan uygun; TR/EN başlık metinleri revize edildi; ruhsat no boş; öne çıkanlarda üç yazı ilgili denetimler sonrası; GVK 89 düzeltmesi (birikimli hayat %50, diğer şahıs sigortaları %100, %15 ve asgari ücret sınırı; eğitim-sağlık %10); diğer eski gönderi düzeltmeleri denetim sonrası; otomatik yayın yok; gizlilik/güvenlik/telefon/doğum günü ayarlarına dokunulmaz; sonuç `12-LINKEDIN-UYGULAMA-RAPORU.md`.
- Karar (Serdar Saraç, 05.12.2026): onaylandı ("uygula").
- Uygulama (Claude, 05.12.2026): TR başlık ve Hakkında, Hizmetler açıklaması, beş deneyim kaydı (unvan, tarih, açıklama), eğitim 1994–1998, iki sertifika (SMMM ruhsatı, ruhsat no boş; PwC iç kontrol), öne çıkanlar 5 bağlantı (Hesaplama Merkezi, Uluslararası ticaret, Türk dizi, Sinema salon, Kooperatif; "Okuyucu soruları" kaldırıldı), ikincil İngilizce profil (başlık ve Hakkında), GVK 89 düzeltme notu ilgili eski gönderiye eklendi. Fotoğraf, kapak, URL, gizlilik/güvenlik/telefon/doğum günü ayarlarına dokunulmadı; yeni gönderi yayımlanmadı, ağa bildirim gitmedi. Önce/sonra raporu `12-LINKEDIN-UYGULAMA-RAPORU.md` (kişisel bilgi içerdiği için depoda değil).
- Son kontrol (Claude, 06.12.2026; ChatGPT'nin 8 maddelik listesi): EN başlık yeniden kaydedildi (bir kayıt sırasında Türkçeye dönmüştü); EN deneyim (5) ve eğitim metinleri eklendi; mükerrer PwC sertifikası silindi; "İlk Halka Arz" yeteneği AFM'ye bağlandı; konum İstanbul, Türkiye; sitede EN/AR/FA Hakkında mezuniyet yılı 1998 yapıldı. Herkese açık görünüm ve site bağlantıları kontrol edildi; mobil görünüm Serdar Bey'in telefon kontrolüne kaldı. Sonuç ChatGPT nihai denetimine (R02) sunuldu.
- Açık: sektör alanı, iletişimde çift web sitesi, Altıoklar/TVS bir aylık örtüşme, yeni yetenekler, öne çıkanlar 4–6 ve diğer eski gönderi notları (denetimler sonrası).
- SNS-LI-001-R02 (ChatGPT nihai denetim, 06.12.2026): uygulama uygun; son kontrol ek değişiklikleri onaylandı (mükerrer PwC kaydı, İlk Halka Arz → AFM, Vergi Danışmanlığı/Muhasebe → SNS ve ruhsat, EN deneyim/eğitim, EN başlık, İstanbul konumu, EN/AR/FA mezuniyet 1998, GVK 89 notu). Site mezuniyet düzeltmesi içerik olarak uygun ama LinkedIn kapsamı dışı: **plan dışı site değişiklikleri için önceden Serdar Bey onayı alınır** (çalışma kuralı).
- R02 son öneriler (Serdar Bey onayına bağlı): sektör → Muhasebe; mükerrer web sitesi kaldırılır, tek bağlantı "Şirket"; yetenek ekleme (Dış Ticaret, Finansal Raporlama, KDV İadesi, Kooperatif Dış Denetimi) ve kontrol (Finansal Yönetim, Bütçe ve Mali Kontrol, İç Kontrol, Proje Finansal Yönetimi, Uluslararası Vergilendirme) ve deneyimlerle ilişkilendirme, mükerrer kayıt yok; Altıoklar/TVS tarihleri teyitsiz değişmez; Türkçe kayıttan sonra EN başlık kontrolü; iki dilde son okuma.
- Takip: başlangıç ölçüsü 05.12.2026 (279 bağlantı, 292 takipçi, haftalık 9 profil görüntüleme, 167–183 gönderi gösterimi, 6 arama görünümü); yeniden ölçüm 04.01.2027. Metricool LinkedIn bağlantısı ayrı iş. Mobil kontrol ve kullanıcı kararlarıyla SNS-LI-001 kapanır; eski gönderilerin mevzuat denetimi SNS-LI-002.

