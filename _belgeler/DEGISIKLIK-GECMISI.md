# Değişiklik geçmişi

> Sitedeki önemli değişikliklerin kaydı. En yeni en üstte. Ayrıntı ve tam fark için Git geçmişi esastır (`git log`).
> Otomatik günlük işler (TCMB kurları, TÜRMOB/İSMMMO duyuruları) ve geçici teknik denemeler burada listelenmez.

Kayıt biçimi: `## YYYY-AA-GG` başlığı altında her değişiklik bir satır; mevzuata dayanan değişikliklerde dayanak (RG tarihi, tebliğ) yazılır.

## 2026-12-25 (taslak: `taslak/sns-3568-rc01`, yayımlanmadı)

- SNS-3568-RC01: R02–R06 kaynak düzeltmeleri güncel ana dal (7180198) üzerine taşındı; üretilmiş sayfalar güncel kur ve duyuru verisiyle yeniden derlendi
- Kasım 2026 bülteni: KDV e-Beyan maddesi genel uyarıya çevrildi (İstanbul'a özgü GİB duyurusu birincil kaynaktan açılamadı); Aralık ajandasına "22 Aralık 2026 güncellemesi" (ÇSGB, 2027 net asgari ücret 36.521,10 TL)
- Pratik Bilgiler: muhtasar ve prim hizmet beyannamesi damga vergisi 939,70 TL (Damga Vergisi Kanunu Genel Tebliği Seri No 71, RG 31.12.2025/33124 5. Mükerrer; önceki metinde 949,70 TL)
- İhracat belgeleri aracında önizlemenin altına genel bilgilendirme notu
- Yazı şablonu: tek ana içerik bölgesi (`<main>`); Dubai yazısındaki tabloya açıklayıcı başlık (ekran okuyucular için)
- Yerel aday ölçüm kodları kapalı derlendi (`SNS_METRICOOL=0`, `SNS_CLOUDFLARE=0`)

## 2026-12-24 (taslak: `taslak/sns-3568-r05`, yayımlanmadı)

- SNS-3568-R05: İhbar hesaplayıcısında tam 18 aylık hizmette 6 haftalık hesaplama varsayımı açıklaması ve 4 haftalık karşılaştırma tablosu (hafta, gün, brüt tutar, brüt fark; iki sonuç toplanmaz); "işçi lehine" gerekçesi kaldırıldı; çıkış tarihinin bildirim tarihi kabul edildiği senaryo açıklamada (4857 m. 17, TBK m. 92/2 benzetmesi). Kıdem, gelir ve damga formülleri değişmedi
- Yat ve tekne sayfasında dört cümle edilgen anlatıma çevrildi (teknik ayrıntılar korundu)
- "Sonucu metin olarak kopyala" düğmesi ve kopyalanan metnin altbilgisi bileşenin diline göre (TR/EN/AR/FA); iş kurma aracında dil değişiminde girilen sayıların değeri korunur (formül değişmedi)
- Konum haritası düğmesi yalnız JavaScript çalışınca görünür; adres ve harici bağlantı her durumda erişilebilir
- Derleme: Metricool ve Cloudflare ölçüm kodları için bağımsız anahtarlar (`SNS_METRICOOL=0`, `SNS_CLOUDFLARE=0`; varsayılan ikisi de açık, yayındaki davranış değişmedi)
- Aralık 2026 bülteni: takvime "Kasım 2026 – Aylık işgücü çizelgesi (kapsamdaki işverenler)" satırı (31.12.2026; İŞKUR Türkçe açıklaması); Seri B Sıra No 21 (RG 03.12.2026/33449) kapsam, kapsam dışı alacaklar (m. 3/2 tam metin), başvuru, %18 faiz, değerlendirme ve m. 5 taksit tablosu için ayrı sayfa (PDF 4 sayfa). Bültenlerde düzeltme tarihi tek kaynaktan; taslakta "yayın günü işlenecek" olarak işaretli

## 2026-12-24 (taslak: `taslak/sns-3568-r04`, yayımlanmadı)

- SNS-3568-R04: Pratik Bilgiler ihbar hesaplayıcısı takvim ayıyla çalışır (4857 m. 17; ay sonunda TBK m. 92/2); tam 18 ayda araç 6 haftayı uygular ve sınır açıklaması gösterir; hatalı tarihte tutar üretilmez (kıdem formülü değişmedi)
- Konum haritası yalnız “Haritayı görüntüle” düğmesiyle yüklenir; önce adres ve Google’a bağlantı kurulacağı açıklaması görünür; KVKK metninde harita satırı dört dilde buna göre
- İş kurma maliyeti aracında ücret alanı etiketleri ve açıklaması dört dilde; yat ve tekne SSS cümlesi; KVKK ve çerez sayfasında tek H1
- Aralık 2026 bülteni: Seri B Sıra No 21 tecilinin kapsamı, kapsam dışı vergiler, taksit koşulları ve başvuru tarihi; VUK 598 ile kalkan ÖKC ve e-Bilet bilgi fişleri ve e-Arşiv seçenekleri. Kasım bülteni: SGK gecikme cezası ve gecikme zammı cümlesi (5510 m. 89)

## 2026-12-24 (taslak: `taslak/sns-3568-r03`, yayımlanmadı)

- SNS-3568-R03: iş kurma maliyeti aracından teklif düğmesi ve teklif isteyen cümle dört dilde kaldırıldı; 54 aracın "İlgili araçlar" kutusundaki "bize yazın" cümlesi ortak kaynaktan kaldırıldı; Hakkımızda bölümünde hedef müşteri ve ekip ifadeleri yerine büronun çalışma alanı; Okuyucu Soruları sayfasında aydınlatma metni bağlantısı; makale niteliğindeki içerikte "büromuz tarafından" ifadeleri kaldırıldı; Hizmetler kart 08 metni dört dilde sadeleştirildi; yıllık izin aracında kıdem dilimi etiketi "5 yıldan fazla, 15 yıldan az" (formül değişmedi)
- Aylık bülten düzeltmesi (Kasım ve Aralık 2026; ilk yayın 04.12.2026, düzeltme 24.12.2026): SGK yemek bedeli istisnası 17.04.2026'dan itibaren 300 TL (7577 sayılı Kanun, SGK Genelgesi 2026/12); yemek bedeli kutusunda "KDV dahil" ifadesi kaldırıldı, "günlük gelir vergisi istisnası"; Kasım bülteninde gecikme zammı maddesi vergi (6183 m. 51; 13.11.2025'ten %3,7, 27.11.2026'dan %3,2) ve SGK (5510 m. 89) olarak ayrıldı; muhtasar ve prim hizmet beyannamesi damga vergisi 939,70 TL (DVK Genel Tebliği Seri No 71); ihbar tablosu 4857 m. 17 ifadesiyle ve belirsiz süreli sözleşme notuyla

## 2026-12-24 (taslak: `taslak/sns-3568-r02`, yayımlanmadı)

- SNS-3568-R02 meslek mevzuatı uyum düzeltmeleri (Haksız Rekabet ve Reklam Yasağı Yönetmeliği m. 8, 13, 19, 21, 22): ana sayfa özgeçmiş metni ve işveren adı tekrarlarının azaltılması, makalelerde kişisel deneyim vurgusunun kaldırılması, geçmiş görev tanımı ("Mali İşler ve Sözleşme Süreçleri") dört dilde, uluslararası koordinasyon metni dört dilde, ruhsat tarihi etiketi, EN/AR/FA unvanın ilk kullanımında Türkiye ve SMMM
- Yapılandırılmış veri: büro kaydında `areaServed` TR; araçlarda sıfır fiyatlı `Offer` kaldırıldı; makalelerde yazar ve yayıncı gerçek kişi
- Hesaplama araçları: 9 araçta sonuç yanına genel bilgilendirme notu; iki değerleme aracında değerleme/bilirkişi raporu notu yenilendi (formüller değişmedi)
- Hizmetler: "Finansal raporlama, bütçe ve mali uzman görüşü" (HMK m. 293, taraf talebiyle; bilirkişilikten ayrı) dört dilde
- KVKK ve çerez metni dört dilde: geniş iddialar fiilî işleyişe göre daraltıldı (Metricool, Cloudflare, GitHub Pages, Microsoft Forms, WhatsApp)
- Aylık bülten PDF revizyonu (Kasım ve Aralık 2026; yayın tarihleri aynı): altbilgide iletişim çağrısı yerine bilgilendirme metni; Aralık bülteninde büroya belge iletim hatırlatması kamuya açık sürümden çıkarıldı; yıllık izin tablosu sınırları 4857 m. 53'e göre düzeltildi. Önceki sürümler Git geçmişinde (`d647ff0`) durur

## 2026-12-20

- SNS Signature R05 tasarımı dört dilde bütün sitede yayına alındı (SNS-UI-010-R05; Serdar Bey onayı): yeni giriş alanı, üst ve mega menüler, geometrik ikonlu Hesaplama Merkezi dizini, SNS Atlas, CC0 fotoğraflar, mobilde kompakt gündem ve altbilgi, harita açılmayınca adres yedeği. Logo, hesap motorları, mevzuat parametreleri, iletişim bilgileri ve sitemap değişmedi (5c34feb; geri dönüş: `yedek/2026-12-20-r05-oncesi`)

## 2026-12-19

- Sitede tek telefon numarası 0538 515 44 54 (SNS kurumsal hattı; hem telefon hem WhatsApp). 0212 444 88 87 bütün sayfalardan, KVKK metninin "Veri sorumlusu" satırından ve bülten altbilgisinden kaldırıldı; tel: bağlantıları yeni hatta gidiyor; yapılandırılmış veriye telephone eklendi (SNS-ILETISIM-002, Serdar Bey kararı 19.12.2026)
- Kurumsal WhatsApp: bütün wa.me bağlantıları 0538 515 44 54'e, dile göre hazır mesaj, sağ altta sabit WhatsApp düğmesi; eski cep numarası kaldırıldı (SNS-ILETISIM-001, 179fead)

## 2026-12-11

- Yazı tipleri artık sitenin kendi sunucusundan yükleniyor; Google Fonts'a istek gitmiyor (SNS-UI-008, SNS-MASTER-R06; Serdar Bey onayı). Aynı yazı tipleri, piksel düzeyinde aynı görünüm; Arapça sayfalarda ilk ziyarette sayfa kayması giderildi (5acd1bd, 4c593c8)
- A1 Plus kurumsal tasarım yayına alındı (SNS-UI-001, SNS-MASTER-R04; Serdar Bey onayı): dört dilde akan TCMB kur bandı ve önceki iş günü değişimi, SNS Gündem bandı, ana sayfa giriş görseli, iki bağlantılı giriş alanı (Hesaplama Merkezi / İletişim), 9 pazarlı hedef pazar haritası, ortak mobil menü; logo ve renkler değişmedi (c264205, f4345dc)
- Kur botu yeni TCMB bülteninde sayfaları da yeniden üretir; yalnız kur/gündem bandı değişebilir, makale ve sitemap tarihleri korunur (dd7cb63)
- Hesaplama Merkezi: araçlar arası aktarımlarda (FOB/CIF → ithalat, ithalat → kâr marjı, packing list → taşıma) tutarlar artık adres satırına yazılmıyor; formüller değişmedi (SNS-D007-28, 32540c8)

## 2026-12-06

- Libya yazısı revize edildi ve yayımlandı (SNS-D002 R02–R04; ChatGPT denetimi, Serdar Bey onayı): Karar 555/2026 (02.11.2026, paralel piyasa dövizi ile ithalata 31.03.2027'ye kadar geçici izin) eklendi, "erteleme ya da değişiklik açıklanmadı" ifadesi kaldırıldı; 449/2026 uygulama tarihi 30.09.2026, bireysel faaliyet istisnası ve geçiş hükmü; PTS (465/2026) üç ölçüt (1 milyon, 750.000, 100.000 USD) Trablus Ticaret Müşavirliği kaynağıyla; CoI ifadesi yumuşatıldı, CoC ürün bazında teyit; UCP 600 md. 14/b–14/c ve 16; 180 gün genel kural; %35'in 31.01.2027'ye kadar İBKB/DAB tarihine bağlı uygulanması; muhasebe örneğinde komisyon ayrı kayıt (Tebliğ 2018-32/48 md. 7/1, Genelge md. 21/2); VUK 280 / 590 sıra no.lu Tebliğ; içindekiler, doğrulama düzeyli mevzuat ve kaynak tablosu, 7 soruluk SSS (FAQPage). URL ve canonical korundu
- Yazı ara başlıkları: `sayfala.py` artık `<h3 id="…">` biçimini de ara başlığa çeviriyor (içindekiler çapaları için); "Yeniden değerleme oranı 2026" yazısındaki eski `<h3>…</h2>` kapanış hatası bununla düzeldi
- Hakkında (EN/AR/FA): mezuniyet yılı 1999 → 1998 düzeltildi (Türkçe biyografi, Serdar Bey beyanı ve LinkedIn ile tutarlı; SNS-LI-001 son kontrolünde bulundu)

## 2026-12-05

- Libya yazısı güncellendi (SNS-D002, R01; Serdar Bey onayı): TCMB İhracat Genelgesi Ek-3 kapsamında %50 tasarruf serbestisi, %35 satışın İBKB/DAB matrahı ve 31.01.2027 (geçici md. 4), 100.000 USD iki senaryo (17.500 / 35.000 USD), Karar 428/2026 (20.08.2026) yıllık işlem tavanı, karar tarihleri 449 (06.09.2026) ve 465 (13.09.2026) LTFU portalına göre; 449 yürürlük tarihi, PTS 750.000 USD ölçütü, Genelge md. 8/4–8/5 ve CoI/CoC teyit bekliyor
- Incoterms aracı (Ö-20261205-03, öneri 4): aynı sevkiyat üzerinden FOB / CFR / CIF sayısal örnek tablosu (50.000 USD FOB, 2.400 USD navlun, %0,30 prim → CIF 52.573,49 USD), formül ve FOB · CFR · CIF kıymet aracına bağlantı; 5 soruluk Sık sorulanlar (FAQPage yapılandırılmış verisi); kaynaklara Incoterms 2020 A5 ve açıklayıcı notlar, UCP 600 md. 20/28, Tek Düzen Hesap Planı 760. Ayrı FOB/CIF yazısı açılmadı. Test: elle hesap doğrulandı, 1280/390 taşma yok, baskıda sorular görünür
- Yazı ↔ araç bağlantıları (Ö-20261205-03, öneri 7): `sayfala.py`'de tek eşleme tablosu (`YAZI_ARAC`, `YAZI_ARAC_DIL`); 18 Türkçe yazıda "Bu konuda hesaplayın" kutusu, 24 araçta "Konuyla ilgili yazılar" kutusu; EN/AR/FA şirket kuruluşu yazıları aynı dilde açılan maliyet aracına (`#dil=`) bağlanır. Test: 21 yazı ve 24 araç kutusunda kırık bağlantı 0, yabancı dil bağlantılarının tamamı kendi dilinde açılıyor, 1280/390 genişlikte taşma yok
- Ölçüm temizliği ek katman (ChatGPT revizyon 1): erişilebilirlik testi, hesaplama testleri ve bülten PDF betiklerinde Playwright Cloudflare/Metricool isteklerini engeller
- Ölçüm temizliği: Cloudflare ve Metricool kodları artık yalnızca snsdanismanlik.com.tr alan adında ve `navigator.webdriver` olmayan (otomasyon dışı) tarayıcıda çalışır; her push'ta localhost üzerinde çalışan erişilebilirlik testi ve yerel testler istatistiğe girmez (Ö-20261205-03, öneri 8)
- Mevduat net getirisi: ChatGPT bağımsız mevzuat denetimi uygulandı; kaynaklar 2006/10731 BKK, 10041, 7332 ve 10680 sayılı kararlarla tamamlandı; hatalı "oranlar 31.12.2026'ya kadar" ifadesi kaldırıldı (geçici 67 süresi 31.12.2030, oranlar sabit değil); açılış/vade yenileme notu; enflasyona bağlı değişken faizli hesap (%0) seçeneği
- Yeni araçlar (Paket 3, vergi): Kurumlar vergisi (KVK 32/7 ihracat 5 puan, 32/8 üretim 1 puan, 32/C asgari vergi; KV GT Seri 26) · Gecikme zammı / gecikme faizi / pişmanlık zammı (6183 md. 51, VUK 112 ve 371; 2010–2026 oran geçmişi) · Serbest meslek makbuzu (GVK 94/2-b, KDV tevkifatı) · Finansman gider kısıtlaması (KVK 11/1-i, 3490 s. CBK) · Örtülü sermaye (KVK 12, 9286 s. CBK) · Hizmet ihracatı kazanç indirimi (KVK 10/1-ğ, GVK 89/1-13, 11257 s. CBK %100) · Tapu harcı (492 s. K. md. 63, (4) s. tarife) · Binek araç gider kısıtlaması (332 s. GV GT); Vergi 16, Gayrimenkul ve araç 7 araç; Pratik Bilgiler gecikme zammı kutusuna ayrıntılı araç bağlantısı
- Yeni araçlar (Paket 2): İşletme sermayesi ihtiyacı, Mevduat net getirisi (2026 stopajı, GVK geç. 67), Reel faiz, Yatırım geri dönüş süresi / NBD / İVO, Bugünkü ve gelecekteki değer, Kur farkı (VUK 280, KDVK 24/c), Kredi erken kapama (TCMB 2020/4 Tebliğ md. 11); Finans kategorisi 19 araç
- Yeni araçlar (Paket 1): Leasing mi kredi mi? (VUK mük. 290, 6361 md. 37), Faktoring maliyeti (6802 BSMV, KDVK 17/4-e), Çek ve senet iskontosu / yıl sonu reeskont (VUK 281/285, 238 s. GT), Başa baş noktası; Finans kategorisi 12 araç
- Değer artış kazancı aracı: 2027 istisnası kesin değil, tahmini 190.000 TL olarak işaretlendi (GVK md. 123/2 yuvarlaması; GİB tebliği bekleniyor)
- `_config.yml`: `kaynak/`, `araclar/`, `README.md` canlı sitede yayından çıkarıldı
- Proje belgeleri: SITE-ENVANTERI (otomatik), SEO-GEO-DURUMU, HESAPLAMA-TESTLERI (çalışan koddan örnek sonuç dökümü); ChatGPT ilk değerlendirmesi karar defterine işlendi
- Hesaplama araçları: Commercial Invoice/Packing List ve Incoterms'e "Nasıl hesaplanır/çalışır" ve kaynak; Kâr marjı (KDVK 28, 7346 s. CBK) ve 12 aylık nakit akışa (KDVK 41/46, VUK-149/2022-12, GVK 98, 5510 md. 88) kaynak; Türkiye'de iş kurma maliyetine TR/EN/AR/FA formül bölümü
- Proje belgeleri: `_belgeler/` (çalışma kuralları, mimari, yol haritası, değişiklik geçmişi, otomatik formül/kaynak dökümü, öneri değerlendirme defteri, ChatGPT proje özeti); başlangıç yedek dalı `yedek/2026-12-05`
- Hakkımızda: Yolculuğum, Neden kendi büromu kurdum, Nasıl çalışırım, Bundan sonrası; mezuniyet 1998, Öner Mali Müşavirlik

## 2026-12-04

- Menü: Hesaplama Merkezi açıklaması kategorilere göre güncellendi
- Menü: Hakkımızda için açılır panel (özgeçmiş, büro, yasal bilgiler); Hakkımızda bölümlerine bağlantı kimlikleri
- Menü: Hesaplama Merkezi paneli simgeli kategori kartları ve sık kullanılanlar
- Hesaplama Merkezi: huzur hakkı, şahıs/limited karşılaştırma, şirket değerleme; likidite aracı vergi borcu taksitlendirme olarak taşındı; gecikme zammı %3,2
- Hesaplama Merkezi: kira geliri vergisi (götürü/gerçek gider) ve gayrimenkul değer artış kazancı (Yİ-ÜFE endeksleme)
- Hesaplama Merkezi: şirkete araç almak mı kiralamak mı (2026 binek otomobil sınırları)
- Hesaplama Merkezi: yıllık izin hakkı ve işsizlik maaşı
- Hesaplama Merkezi: 12 aylık nakit akış projeksiyonu ve finansal oran analizi; değerlemede EBITDA ifadesi
- Menü: Hesaplama Merkezi çerçeveli ve kalın vurgulu
- İletişim: serdar.sarac@ adresi ilk sırada (TR/EN/AR/FA)
- Hesaplama Merkezi: kâr dağıtımı ve temettü vergisi
- Hesaplama Merkezi: şirketten para çekme, finansal sağlık testi, şirketim ne kadar eder, Türkiye'de iş kurma maliyeti (TR/EN/AR/FA), gerçek vergi yükü; şahıs/limited aracına ciro, gider, personel ve işletme maliyetleri
- Hesaplama Merkezi SEO: araç sayfalarına WebApplication ve BreadcrumbList verisi, güncelleme tarihi ve hazırlayan, ilgili araçlar bloğu; site haritasına lastmod
- Uluslararası proje kârlılığı ve ÇVÖA ülke rehberi; serdar.sarac@ iletişimde ilk sırada
- Aylık bülten bölümü: /bulten/ arşivi, Kasım ve Aralık 2026 bültenleri, PDF'ler; Rehberler bandı ve Gündem menüsüne bağlantı
- Ana ekrana ekle: LinkedIn, Instagram, X vb. uygulama içi tarayıcıları tanı; Safari/Chrome'da açma düğmesi ve bağlantı kopyalama
- İstatistik: büro cihazları için ?sayma=1 ile kendi ziyaretlerini saymama

## 2026-12-03

- 72 ay taksit yazısı yayımlanan tebliğe göre güncellendi (Tahsilat GT B-21, RG 03.12.2026); gecikme zammı yazısında not güncellendi
- Sosyal medya: 72 ay taksit tebliğ görsel ve video
- Hesaplama Merkezi: likidite oranı ve taksit süresi aracı (Tahsilat GT B-21); 72 ay yazısından bağlantı
- 72 ay taksit yazısına likidite oranı aracı bağlantıları ve çağrı kutusu
- Menü: Hesaplama Merkezi altına likidite oranı aracı
- Hesaplama Merkezi: kredi hesaplama aracı (taksit, KKDF/BSMV, tahsis, yıllık maliyet oranı, ödeme planı); menü ve katalog
- Kredi hesaplama: vadeye göre maliyet grafiği, ticari kredi türleri (TL, rotatif, spot, döviz, ihracat), geri ödeme şekilleri, KKDF/BSMV tablosu
- Hesaplama Merkezi: kategori kartları, arama, kategoriye göre araç listesi; menü ve sayfa yolları kategorilere göre
- Hesaplama Merkezi: yurt dışı ödeme stopajı ve gross-up, kira stopajı, amortisman araçları; uluslararası ve gayrimenkul kategorileri açıldı

## 2026-12-01

- Yeni yazı: Gecikme zammı %3,2, tecil faizi %29 (RG 27.11.2026); 72 ay taksit yazısı güncellendi
- Sosyal medya: gecikme zammı ve tecil faizi görsel ve video

## 2026-11-29

- Yeni yazi: 2026 yil sonu yeniden degerleme (VUK mük. 298/C, %27,83)
- Yeniden degerleme hesaplayici (298/C) ve Hesaplama Merkezi icin kurulabilir uygulama (PWA)
- Ust menude titreme duzeltmesi (daralma esiginde histerezis), menuye 'Telefona uygulama olarak ekle'
- Uygulama kurulumu: sayfa ici kutu yerine mobilde alt bant ve adim adim ekleme penceresi
- Yeni yazi: vergi borclarina 72 aya kadar taksit, tecil faizi %18
- Alt bilgi ve schema: X ve Instagram bağlantıları
- Metricool ziyaret ölçümü (çerezsiz) ve gizlilik metinlerine bildirim
- Facebook bağlantısı ve sosyal medya görselleri (/sosyal/)
- Hesaplama Merkezi: nefes molası; X kullanıcı adı SerdarSaracSMMM
- İletişim: ana sayfa ve iletişim sayfasında canlı Google Haritası
- Facebook bağlantısı: facebook.com/serdarsaracsmmm
- Sosyal medya: 72 ay taksit kısa video
- Yeni yazı: Bilgi fişi kalkıyor, yazarkasadan e-Arşiv fatura (VUK 598); sosyal medya görsel ve video

## 2026-11-26

- Gündem: 2026 yeniden değerleme oranı ve VUK 598 e-belge değişiklikleri; ziyaret sayacı musavir34 Cloudflare hesabına taşındı

## 2026-11-22

- Üst kısımda Rehberler bağlantısı (Şirket işlemleri · Yabancılar için şirket kurma)
- Sektör SSS'leri, yurt dışı proje teklif aracı, LED + yurt dışı kurulum yazısı, Hakkımızda proje kartı

## 2026-11-21

- Yeni yazı: Libya'ya ihracatta akreditif ve tahsilat; Uluslararası sayfasına SSS (TR/EN, FAQPage)
- Yeni sayfa: Şirket İşlemleri Rehberi (genel kurul/YK yetkileri, pay devri, yeni ortak, tek ortaklık, vergi)
- Şirket İşlemleri Rehberi: ana sayfa, Gündem menüsü ve yazılar sayfasından bağlantı
- IndexNow (Bing/Yandex anlık bildirim) ve zenginleştirilmiş yazar/büro yapılandırılmış verisi
- IndexNow: elle calistirmada tum site haritasini bildir
- Arapça bölüm yayında (anadil kontrolünden geçti); İngilizce ile eşitleme: giriş cümlesi, maliyet tablosu, SSS
- Hizmet bölgelerine Mısır ve İran eklendi (yapılandırılmış veri)
- Yeni yazı: Yabancıların Türkiye'de şirket kurması; Farsça bölüm yayında (anadil kontrolünden geçti)
- Taslak: Yabancıların şirket kurması rehberi EN/AR/FA çevirileri
- Erişilebilirlik: kaydırılabilir tablolar klavyeyle odaklanabilir
- Yeni okuyucu sorusu: Mal ihracatı ve yurt dışına mimarlık hizmeti; KVK 32/7 kapsam düzeltmesi (hizmet ihracatı dahil)

## 2026-11-20

- Uluslararası ticaret: boş [$] kârlılık tablosu yerine kalem/kapsam/hesaplama aracı tablosu (TR/EN)

## 2026-11-19

- Büro kaydına Google İşletme Profili bağlantısı
- İngilizce bölüm: /en/ altında 6 sayfa ve 1 yazı, dil seçici, hreflang
- İngilizce başlıklar dengeli satır kırılımıyla
- Bing Webmaster Tools doğrulama etiketi
- Yandex Webmaster doğrulama dosyası
- Ana sayfa: dış ticaret odağı (Libya, Katar, Irak) giriş cümlesine eklendi (TR/EN)

## 2026-11-18

- Ziyaret sayacı: Cloudflare Web Analytics (çerezsiz) tüm sayfalara eklendi; çerez politikası güncellendi
- Doğrulanmamış büro sicil numarası (27853) siteden kaldırıldı; oda sicil ve ruhsat no aynen duruyor
- Büro sicil no 27853 geri eklendi (İSMMMO şirket bilgileri ekranıyla doğrulandı)
- Adres resmî belgelere göre düzeltildi: Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2 (vergi levhası ve oda faaliyet belgesi)
- Google Search Console doğrulama dosyası
- İlk okuyucu sorusu yazısı: ihracatta vergisel avantajlar
- Okuyucu soruları: son güncelleme tarihi en yeni yanıta göre
- Yapılandırılmış büro verisi (schema.org) ve llms.txt

## 2026-11-14

- Eski adreslerden gelenleri ana sayfaya yönlendir
- Yönlendirme hedefini index.html yap
- Döviz bandı: kurumsal yazı tipi, telefonda tek satır
- Açılır menü (PwC tarzı): Hizmetler, Sektörler, Yat & Tekne, Uluslararası, Yazılar, Pratik Bilgiler
- Sekme simgesi (S logo) ve menü açılış efekti
- Gündem sayfası, ana sayfada canlı TÜRMOB/İSMMMO başlıkları, günde üç kez otomatik güncelleme
- Sayfalar ayrı adreslere bölündü (Google için), sitemap.xml ve robots.txt eklendi; eski #bağlantılar yeni adreslere yönleniyor
- Belgeler: Hakkımızda'da tam liste, ilgili sayfalarda tek satırlık notlar
- SNS İş Dünyası Hesaplama Merkezi: ana sayfa ve packing list / taşıma ağırlığı aracı (PDF çıktılı); menüde Hesaplama Merkezi
- Hesaplama Merkezi: CBM/konteyner, FOB-CFR-CIF, ithalat maliyeti ve kur dönüşümü araçları; kurlara TCMB satış kuru eklendi
- ExcelJS 4.4.0 (MIT)
- İhracat belgeleri: kendi logolu Commercial Invoice ve Packing List (PDF + düzenlenebilir Excel), taslak kaydetme; ExcelJS sitede barındırılıyor
- Proforma Invoice, KDV tevkifatı ve kâr marjı araçları; ithalat maliyetinden kâr marjına aktarım; belgelerde İngilizce büyük harf düzeltmesi
- Proforma Invoice: üstte belge türü seçimi, #proforma bağlantısı, menüde ayrı giriş
- Paylaşım görselleri (Open Graph) ve sosyal medya etiketleri
- Incoterms 2020 rehberi: kural seçme yardımcısı, masraf/risk tablosu, 11 kural karşılaştırması
- Taşıma şekli karşılaştırma aracı; packing list'ten aktarım
- Yazı inceleme aracı; onay bekleyen taslaklar depoya alınmıyor
- 12 yazı ayrı sayfalarda: mevzuata göre güncellenmiş metinler, paylaşım kartları, eski bağlantı yönlendirmeleri
- Yat ve tekne Sektörler altına alındı: üst menü, ana sayfa vurgu bölümü ve koyu karo kaldırıldı
- Kur bandına pariteler (EUR/USD, GBP/USD, EUR/GBP, USD/QAR); mesai paneli: 8 şehir, mesai/hafta sonu durumu, saat farkı
- Mesai paneline Shenzhen eklendi
- Üst bölüm: beyaz zemin, ince alt çizgi, dolgulu İletişim düğmesi, masaüstünde sabit ve kaydırınca sıkışan menü
- Ticari faturaya menşe beyanı (origin declaration): 6.000 EUR kontrolü, onaylanmış ihracatçı no, kümülasyon ifadesi, PDF/Excel; sabit menüde bölüm bağlantısı kaydırma payı
- Teknik sağlık: yazı tipleri engellemeden yüklenir, kur bandı ve menü etiketleri sunucuda hazır (kayma yok), metin kontrastı, başlık sırası, form etiketleri
- Erişilebilirlik: içeriğe geç bağlantısı, belirgin klavye odağı, kur bandı ve saat için ekran okuyucu etiketleri, hesap sonuçlarının bildirilmesi, erişilebilirlik beyanı sayfası
- Odaya kayıtlı büro unvanı, büro sicil no ve oda kayıt tarihi (mesleğe başlama) eklendi
- Pratik bilgiler: muhtasar ve prim hizmet beyannamesi damga vergisi 949,70 TL; kaldırılan Form Ba/Bs takvimden çıkarıldı; 7577 s. Kanunla 300 TL SGK yemek istisnası
- Ana sayfa: güncel yazılar öne alındı (hizmet ihracatı %100, KURGAN, e-ticaret gümrüğü)
- Ana sayfaya erişilebilirlik bölümü, iletişim notuna bildirim cümlesi
- Erişilebilirlik ve içerik: canlı vergi takvimi, Kısaca kutuları, sonucu kopyala, İngilizce terim işaretleme, tablo başlıkları, hareketi azalt, otomatik axe testi
- Erişilebilirlik testi: axe için tarayıcı bağlamı
- Erişilebilirlik testi bulguları: kaydırılan alanlara klavye erişimi, form etiketleri, kontrast
- Okuyucu soruları bölümü: isimsiz, genel yazı olarak yanıt; menü, yazılar ve KVKK bağlantıları
- Okuyucu soruları: Soru gönder düğmesi Microsoft Forms'a bağlandı; e-posta yedek yol olarak kaldı; KVKK notu güncellendi

## 2026-11-13

- SNS Danışmanlık sitesi: ilk yayın

## 2026-12-25 (taslak: `taslak/sns-3568-rc02`, yayımlanmadı)
RC01 (`94ede51`) son kontrolü; temel uzak main `7180198`. Canlı yayın onayı yoktur.
- Bültenler: aylık turizm payı satırları “(kapsamdaki kurumlar vergisi mükellefleri)” ile sınırlandı (Kasım: Ekim 2026 · 30.11.2026; Aralık: Kasım 2026 · 31.12.2026); düzeltme listelerine “turizm payı kapsamı” eklendi.
- Kasım bülteni META özeti ve başlık listesindeki İstanbul’a özgü e-Beyan geçiş ifadesi, DEN-086 genel uyarısıyla uyumlu hâle getirildi.
- SGK istisnaları notu: dayanağı bulunamayan “Nakit ödenen yemek bedeline KDV eklenmez” cümlesi çıkarıldı; nakit ödeme hâli tablo satırında (“nakit veya kart … 300,00 TL”, SGK Genelgesi 2026/12) zaten yer alır.
- Gizlilik ve çerez metinleri (TR/EN/AR/FA) ve EN/AR/FA iletişim notları: ölçüm araçları (Metricool, Cloudflare Web Analytics) kapalı olduğundan bu araçlara ilişkin cümle ve maddeler çıkarıldı; barındırma, harita, Forms ve WhatsApp açıklamaları korundu. “Son güncelleme” alanı yayın günü işlenecek.
- `araclar/sayfala.py`: ölçüm kodları varsayılan olarak kapalı (`SNS_METRICOOL=1` / `SNS_CLOUDFLARE=1` ile açılır); kur botunun ortam değişkeni vermeden yaptığı derleme artık kodları geri getirmez. İş akışı dosyalarına dokunulmadı.

## 2026-12-25 (taslak: `taslak/sns-3568-rc02b`, yayımlanmadı)
Temel güncel uzak main `344ddeb` (duyuru botu). RC02 kaynak düzeltmeleri bu temel üzerine aynen uygulandı.
- Tarih yer tutucuları kaldırıldı (R02 talimatı 1.2): düzeltme tarihi belirlenmediği için bültenlerde “Düzeltme: …” satırı tarihsiz “Düzeltilen konular: …” olarak kalır; gizlilik ve çerez metinlerinde (dört dil) “son güncelleme” satırı gizlendi. Tarih uydurulmadı. Gerçek gün verildiğinde META `duzeltme` ve dört dildeki son güncelleme satırı doldurulup yeniden derlenir.
- `araclar/sayfala.py`: çözülmemiş `%DUZELTME%` kalırsa derleme durur.
