# Hesaplama araçları: formüller ve mevzuat kaynakları

> Bu dosya `araclar/belge_hesap.py` tarafından araç sayfalarından **otomatik** üretilir; elle düzenlemeyin.
> Bir formül veya kaynak değişecekse ilgili `kaynak/hesap/*.html` dosyası düzeltilir, sonra `python3 araclar/sayfala.py` çalıştırılır.

Toplam araç: 54

## İçindekiler

- [Amortisman hesaplama: normal ve azalan bakiyeler, binek otomobil sınırı](#amortisman-hesaplama-normal-ve-azalan-bakiyeler-binek-otomobil-sınırı) · `/hesaplama-merkezi/amortisman/`
- [Şirkete araç almak mı, kiralamak mı? 2026 binek otomobil karşılaştırması](#şirkete-araç-almak-mı-kiralamak-mı-2026-binek-otomobil-karşılaştırması) · `/hesaplama-merkezi/arac-al-kirala/`
- [Başa baş noktası (break-even) hesaplama](#başa-baş-noktası-break-even-hesaplama) · `/hesaplama-merkezi/basa-bas-noktasi/`
- [Binek araç gider kısıtlaması hesaplama 2026: kira sınırı, ÖTV-KDV, amortisman ve %70 kuralı](#binek-araç-gider-kısıtlaması-hesaplama-2026-kira-sınırı-ötv-kdv-amortisman-ve-70-kuralı) · `/hesaplama-merkezi/binek-arac-gider-kisitlamasi/`
- [Çek ve senet iskontosu ile yıl sonu reeskont hesaplama (VUK 281)](#çek-ve-senet-iskontosu-ile-yıl-sonu-reeskont-hesaplama-vuk-281) · `/hesaplama-merkezi/cek-senet-iskonto/`
- [Çifte vergilendirmeyi önleme anlaşmaları: ülke bazlı stopaj oranları rehberi](#çifte-vergilendirmeyi-önleme-anlaşmaları-ülke-bazlı-stopaj-oranları-rehberi) · `/hesaplama-merkezi/cifte-vergilendirme-anlasmalari/`
- [Gayrimenkul değer artış kazancı vergisi 2026: Yİ-ÜFE endeksleme ve 150.000 TL istisna](#gayrimenkul-değer-artış-kazancı-vergisi-2026-yi-üfe-endeksleme-ve-150000-tl-istisna) · `/hesaplama-merkezi/deger-artis-kazanci/`
- [Kredi erken kapama hesaplama: kalan anapara, erken ödeme ücreti ve faiz tasarrufu](#kredi-erken-kapama-hesaplama-kalan-anapara-erken-ödeme-ücreti-ve-faiz-tasarrufu) · `/hesaplama-merkezi/kredi-erken-kapama/`
- [Faktoring maliyeti hesaplama: net ele geçen tutar ve yıllık maliyet](#faktoring-maliyeti-hesaplama-net-ele-geçen-tutar-ve-yıllık-maliyet) · `/hesaplama-merkezi/faktoring-maliyeti/`
- [Finansal oran analizi: bilanço ve gelir tablosu analizi](#finansal-oran-analizi-bilanço-ve-gelir-tablosu-analizi) · `/hesaplama-merkezi/finansal-oran-analizi/`
- [Şirket finansal sağlık testi: likidite, borçluluk, kârlılık ve risk puanı](#şirket-finansal-sağlık-testi-likidite-borçluluk-krlılık-ve-risk-puanı) · `/hesaplama-merkezi/finansal-saglik-testi/`
- [Finansman gider kısıtlaması hesaplama (KVK 11/1-i, %10 KKEG)](#finansman-gider-kısıtlaması-hesaplama-kvk-111-i-10-kkeg) · `/hesaplama-merkezi/finansman-gider-kisitlamasi/`
- [Gecikme zammı, gecikme faizi ve pişmanlık zammı hesaplama (oran değişiklikleriyle, 2026)](#gecikme-zammı-gecikme-faizi-ve-pişmanlık-zammı-hesaplama-oran-değişiklikleriyle-2026) · `/hesaplama-merkezi/gecikme-zammi-faizi/`
- [Şirketimin gerçek vergi yükü: kurumlar vergisi, asgari vergi, KKEG ve diğer vergilerle efektif oran](#şirketimin-gerçek-vergi-yükü-kurumlar-vergisi-asgari-vergi-kkeg-ve-diğer-vergilerle-efektif-oran) · `/hesaplama-merkezi/gercek-vergi-yuku/`
- [Hizmet ihracatı kazanç indirimi hesaplama 2026: %100 indirim, asgari kurumlar vergisi etkisi (KVK 10/1-ğ, GVK 89/1-13)](#hizmet-ihracatı-kazanç-indirimi-hesaplama-2026-100-indirim-asgari-kurumlar-vergisi-etkisi-kvk-101-ğ-gvk-891-13) · `/hesaplama-merkezi/hizmet-ihracati-kazanc-indirimi/`
- [Huzur hakkı hesaplama 2026: brütten nete, netten brüte](#huzur-hakkı-hesaplama-2026-brütten-nete-netten-brüte) · `/hesaplama-merkezi/huzur-hakki/`
- [Commercial Invoice, Proforma Invoice ve Packing List hazırlama](#commercial-invoice-proforma-invoice-ve-packing-list-hazırlama) · `/hesaplama-merkezi/ihracat-belgeleri/`
- [Incoterms 2020 rehberi: masraf ve risk kimde?](#incoterms-2020-rehberi-masraf-ve-risk-kimde) · `/hesaplama-merkezi/incoterms/`
- [Türkiye'de iş kurmanın maliyeti: yabancı yatırımcılar için kuruluş, personel, ofis ve vergi](#türkiyede-iş-kurmanın-maliyeti-yabancı-yatırımcılar-için-kuruluş-personel-ofis-ve-vergi) · `/hesaplama-merkezi/turkiyede-is-kurma-maliyeti/`
- [İşletme sermayesi ihtiyacı ve nakit dönüşüm süresi hesaplama](#işletme-sermayesi-ihtiyacı-ve-nakit-dönüşüm-süresi-hesaplama) · `/hesaplama-merkezi/isletme-sermayesi-ihtiyaci/`
- [İşsizlik maaşı hesaplama 2026: hak kazanma şartları ve tahmini ödeme](#işsizlik-maaşı-hesaplama-2026-hak-kazanma-şartları-ve-tahmini-ödeme) · `/hesaplama-merkezi/issizlik-maasi/`
- [İthalat maliyeti hesaplama](#ithalat-maliyeti-hesaplama) · `/hesaplama-merkezi/ithalat-maliyeti/`
- [Kâr dağıtımı ve temettü vergisi: ortağın eline geçecek net tutar](#kr-dağıtımı-ve-temettü-vergisi-ortağın-eline-geçecek-net-tutar) · `/hesaplama-merkezi/kar-dagitimi/`
- [Kâr marjı ve kâr oranı hesaplama](#kr-marjı-ve-kr-oranı-hesaplama) · `/hesaplama-merkezi/kar-marji/`
- [KDV tevkifatı hesaplama 2026](#kdv-tevkifatı-hesaplama-2026) · `/hesaplama-merkezi/kdv-tevkifati/`
- [Kira geliri vergisi 2026: götürü gider mi, gerçek gider mi?](#kira-geliri-vergisi-2026-götürü-gider-mi-gerçek-gider-mi) · `/hesaplama-merkezi/kira-geliri-vergisi/`
- [Kira stopajı ve brüt–net kira hesaplama](#kira-stopajı-ve-brütnet-kira-hesaplama) · `/hesaplama-merkezi/kira-stopaj/`
- [FOB, CFR ve CIF kıymet hesaplama](#fob-cfr-ve-cif-kıymet-hesaplama) · `/hesaplama-merkezi/fob-cif/`
- [CBM ve konteyner doluluğu hesaplama](#cbm-ve-konteyner-doluluğu-hesaplama) · `/hesaplama-merkezi/konteyner/`
- [Kredi hesaplama: taksit, faiz, KKDF, BSMV ve ödeme planı](#kredi-hesaplama-taksit-faiz-kkdf-bsmv-ve-ödeme-planı) · `/hesaplama-merkezi/kredi-hesaplama/`
- [Kur farkı hesaplama: dövizli alacak, borç ve banka hesaplarının dönem sonu değerlemesi (VUK 280)](#kur-farkı-hesaplama-dövizli-alacak-borç-ve-banka-hesaplarının-dönem-sonu-değerlemesi-vuk-280) · `/hesaplama-merkezi/kur-farki-hesaplama/`
- [TCMB kuru ile döviz çevirme](#tcmb-kuru-ile-döviz-çevirme) · `/hesaplama-merkezi/kur-donusumu/`
- [Kurumlar vergisi hesaplama 2026: indirimli oranlar, asgari kurumlar vergisi ve mahsup](#kurumlar-vergisi-hesaplama-2026-indirimli-oranlar-asgari-kurumlar-vergisi-ve-mahsup) · `/hesaplama-merkezi/kurumlar-vergisi/`
- [Leasing mi kredi mi? Finansal kiralama ile banka kredisi karşılaştırması](#leasing-mi-kredi-mi-finansal-kiralama-ile-banka-kredisi-karşılaştırması) · `/hesaplama-merkezi/leasing-kredi-karsilastirma/`
- [Mevduat faizi net getiri hesaplama: stopaj, bileşik getiri ve reel getiri (2026)](#mevduat-faizi-net-getiri-hesaplama-stopaj-bileşik-getiri-ve-reel-getiri-2026) · `/hesaplama-merkezi/mevduat-net-getiri/`
- [12 aylık nakit akış projeksiyonu: tahsilat, ödeme, KDV ve kredi](#12-aylık-nakit-akış-projeksiyonu-tahsilat-ödeme-kdv-ve-kredi) · `/hesaplama-merkezi/nakit-akis-projeksiyonu/`
- [Örtülü sermaye hesaplama (KVK 12): ortaktan borç, öz sermayenin üç katı, KKEG ve kâr payı stopajı](#örtülü-sermaye-hesaplama-kvk-12-ortaktan-borç-öz-sermayenin-üç-katı-kkeg-ve-kr-payı-stopajı) · `/hesaplama-merkezi/ortulu-sermaye/`
- [Packing list ve taşıma ağırlığı hesaplama](#packing-list-ve-taşıma-ağırlığı-hesaplama) · `/hesaplama-merkezi/packing-list/`
- [Şirketimden nasıl para çekmeliyim? Ücret, huzur hakkı ve kâr payı karşılaştırması](#şirketimden-nasıl-para-çekmeliyim-ücret-huzur-hakkı-ve-kr-payı-karşılaştırması) · `/hesaplama-merkezi/sirketten-para-cekme/`
- [Uluslararası proje kârlılığı: yerel vergiler, proje giderleri ve Türkiye'de kurumlar vergisi](#uluslararası-proje-krlılığı-yerel-vergiler-proje-giderleri-ve-türkiyede-kurumlar-vergisi) · `/hesaplama-merkezi/uluslararasi-proje-karliligi/`
- [Yurt dışı proje teklif maliyeti hesaplama](#yurt-dışı-proje-teklif-maliyeti-hesaplama) · `/hesaplama-merkezi/yurt-disi-proje-teklifi/`
- [Reel faiz hesaplama: enflasyondan arındırılmış getiri ve maliyet](#reel-faiz-hesaplama-enflasyondan-arındırılmış-getiri-ve-maliyet) · `/hesaplama-merkezi/reel-faiz/`
- [Şahıs şirketi mi, limited şirket mi? 2026 vergi yükü karşılaştırma](#şahıs-şirketi-mi-limited-şirket-mi-2026-vergi-yükü-karşılaştırma) · `/hesaplama-merkezi/sahis-limited-karsilastirma/`
- [Serbest meslek makbuzu hesaplama 2026: brütten nete, netten brüte, stopaj ve KDV tevkifatı](#serbest-meslek-makbuzu-hesaplama-2026-brütten-nete-netten-brüte-stopaj-ve-kdv-tevkifatı) · `/hesaplama-merkezi/serbest-meslek-makbuzu/`
- [Şirket değerleme: net aktif değer, FAVÖK (EBITDA) çarpanı ve indirgenmiş nakit akışı](#şirket-değerleme-net-aktif-değer-favök-ebitda-çarpanı-ve-indirgenmiş-nakit-akışı) · `/hesaplama-merkezi/sirket-degerleme/`
- [Şirketim ne kadar eder? Ciro, EBITDA ve sektör çarpanlarıyla değer aralığı](#şirketim-ne-kadar-eder-ciro-ebitda-ve-sektör-çarpanlarıyla-değer-aralığı) · `/hesaplama-merkezi/sirketim-ne-kadar-eder/`
- [Tapu harcı hesaplama 2026: alıcı ve satıcı payı, emlak vergisi değeri, döner sermaye](#tapu-harcı-hesaplama-2026-alıcı-ve-satıcı-payı-emlak-vergisi-değeri-döner-sermaye) · `/hesaplama-merkezi/tapu-harci/`
- [Taşıma şekli karşılaştırma: ekspres, hava, kara, deniz](#taşıma-şekli-karşılaştırma-ekspres-hava-kara-deniz) · `/hesaplama-merkezi/tasima-karsilastirma/`
- [Vergi borcu taksitlendirme (72 ay, %18) ve likidite oranı](#vergi-borcu-taksitlendirme-72-ay-18-ve-likidite-oranı) · `/hesaplama-merkezi/vergi-borcu-taksitlendirme/`
- [Yatırım geri dönüş süresi, net bugünkü değer (NBD) ve iç verim oranı (İVO)](#yatırım-geri-dönüş-süresi-net-bugünkü-değer-nbd-ve-iç-verim-oranı-ivo) · `/hesaplama-merkezi/yatirim-geri-donus-suresi/`
- [Yeniden değerleme hesaplama (VUK mük. 298/Ç)](#yeniden-değerleme-hesaplama-vuk-mük-298ç) · `/hesaplama-merkezi/yeniden-degerleme/`
- [Yıllık izin hakkı hesaplama: kıdem ve yaşa göre izin günü](#yıllık-izin-hakkı-hesaplama-kıdem-ve-yaşa-göre-izin-günü) · `/hesaplama-merkezi/yillik-izin/`
- [Yurt dışı ödemelerde stopaj, gross-up ve sorumlu sıfatıyla KDV](#yurt-dışı-ödemelerde-stopaj-gross-up-ve-sorumlu-sıfatıyla-kdv) · `/hesaplama-merkezi/yurt-disi-odeme-stopaj/`
- [Bugünkü ve gelecekteki değer hesaplama: paranın zaman değeri](#bugünkü-ve-gelecekteki-değer-hesaplama-paranın-zaman-değeri) · `/hesaplama-merkezi/bugunku-gelecekteki-deger/`

---

## Amortisman hesaplama: normal ve azalan bakiyeler, binek otomobil sınırı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/amortisman/`
- Kaynak dosya: `kaynak/hesap/amortisman.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Normal oran** `= 1 ÷ faydalı ömür` · **Azalan bakiyeler oranı** `= normal oran × 2`, en çok %50
**Normal yöntem** `her yıl = maliyet × oran`
**Azalan bakiyeler** `her yıl = net değer × oran`; son yılda kalan net değerin tamamı ayrılır
**Binek otomobilde kıst amortisman** `ilk yıl = yıllık tutar × kalan ay ÷ 12`; ayrılamayan kısım ömrün sonunda ayrılır
**Binek otomobil sınırı** `gider yazılabilir = amortisman × sınır ÷ maliyet` (maliyet sınırı aşıyorsa); farkı kanunen kabul edilmeyen gider

### Uyarılar ve sınırlar

Faydalı ömürler VUK Genel Tebliğleri ekindeki amortisman listesinden alınmalıdır. Amortisman, iktisadi kıymetin aktife girdiği yıldan itibaren yıllık olarak ayrılır; binek otomobiller dışında kıst amortisman uygulanmaz. Azalan bakiyeler yöntemi işletme hesabı esasında defter tutanlarca kullanılamaz. Binek otomobil sınırları iktisap yılına göre uygulanır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 213 sayılı VUK md. 313–321: amortisman, normal ve azalan bakiyeler yöntemi, binek otomobillerde kıst amortisman (md. 320)
- 193 sayılı GVK md. 40/5 ve 68/7; 5520 sayılı KVK md. 11: binek otomobil amortisman ve gider sınırları
- Gelir Vergisi Genel Tebliği (Seri No: 332): 2026 yılı binek otomobil tutarları


---

## Şirkete araç almak mı, kiralamak mı? 2026 binek otomobil karşılaştırması

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/arac-al-kirala/`
- Kaynak dosya: `kaynak/hesap/arac-al-kirala.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Alımda KDV** binek otomobil alımında ödenen KDV indirilemez; ÖTV ile birlikte ya ilk yıl gider yazılır (toplam 1.200.000 TL'ye kadar) ya da maliyete eklenir
**Amortisman** 5 yıl, yıllık %20; gider yazılabilen kısım `= amortisman × sınır ÷ amortismana esas bedel`; sınır ÖTV ve KDV gider yazıldıysa 1.380.000 TL (vergiler hariç bedel), maliyete eklendiyse 2.600.000 TL
**Sahiplik giderleri ve kredi faizi** `en fazla %70'i gider`; alım yılının faizi maliyete eklenir
**Kira** her araç için aylık `46.000 TL'ye kadar` gider; bu kısmın KDV'si indirilir, aşan kira ve KDV'si kanunen kabul edilmeyen gider
**Süre sonu** `satış bedeli − vergi × (satış bedeli − net defter değeri)`
**Bugünkü değer** `Σ net nakit çıkışıy ÷ (1 + iskonto)y`

### Uyarılar ve sınırlar

Hesap yıllık dönemlerle yapılır; alımın yıl başında yapıldığı, vergi tasarrufunun aynı yıl gerçekleştiği ve indirilecek KDV'nin hesaplanan KDV'den mahsup edilebildiği varsayılır. Binek otomobilde ilk yıl kıst amortisman uygulanır; alım ayı amortismanı dağıtır, toplamı değiştirmez. Yakıt her seçenekte aynı olduğu için dahil edilmemiştir. Satışta hesaplanacak KDV ve matrahı, finansal kiralama, kamyonet ve ticari araçlar (87.03 dışı) bu hesabın dışındadır; ticari araçlarda gider kısıtı uygulanmaz ve alış KDV'si indirilebilir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 40/1, 40/5, 40/7 ve 68; 5520 sayılı Kurumlar Vergisi Kanunu md. 8 ve 11: binek otomobil kira, gider ve amortisman sınırları
- 332 Seri No.lu Gelir Vergisi Genel Tebliği (RG 31.12.2025): 2026 için aylık kira 46.000 TL, ÖTV+KDV gider 1.200.000 TL, amortisman 1.380.000 / 2.600.000 TL
- 3065 sayılı KDV Kanunu md. 30/b (binek otomobil alış KDV'si indirilemez) ve 30/d (kanunen kabul edilmeyen giderlere ait KDV)
- 213 sayılı Vergi Usul Kanunu md. 313–320 ve 333 Sıra No.lu VUK Genel Tebliği (binek otomobil faydalı ömrü 5 yıl)
- GİB özelgeleri: aktifleştirmeyi izleyen dönemlerde binek otomobil kredi faizinin en fazla %70'i gider; kira bedeline %70 kısıtı uygulanmaz, aylık tutar sınırı uygulanır


---

## Başa baş noktası (break-even) hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/basa-bas-noktasi/`
- Kaynak dosya: `kaynak/hesap/basa-bas.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Birim katkı payı** `= birim fiyat − birim değişken maliyet`
**Katkı payı oranı** `= birim katkı payı ÷ birim fiyat`
**Başa baş adedi** `= sabit giderler ÷ birim katkı payı` (yukarı yuvarlanır)
**Başa baş cirosu** `= sabit giderler ÷ katkı payı oranı`
**Hedef kâr için adet** `= (sabit giderler + hedef kâr) ÷ birim katkı payı`
**Güvenlik marjı** `= (planlanan satış − başa baş satış) ÷ planlanan satış`
**Faaliyet kaldıracı** `= toplam katkı payı ÷ vergi öncesi kâr`: satıştaki %1 değişimin kârı yaklaşık kaç % değiştirdiği
**Vergi sonrası kâr** `= vergi öncesi kâr × (1 − kurumlar vergisi oranı)`; zarar varsa vergi hesaplanmaz

### Uyarılar ve sınırlar

Sabit ve değişken gider ayrımını doğru yapmak sonucu en çok etkileyen adımdır: satışla birlikte artan her gider (malzeme, satış komisyonu, kargo, pazaryeri payı, satışa bağlı prim) değişkendir; satış olmasa da ödenen giderler (kira, sabit personel, muhasebe, sigorta, kredi faizi) sabittir. Birden fazla ürün satılıyorsa ortalama fiyat ve ortalama değişken maliyet kullanılır; ürün karması değişirse başa baş noktası da değişir. Tutarlar KDV hariç girilmelidir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- Maliyet–hacim–kâr (başa baş) analizi: maliyet ve yönetim muhasebesinde genel kabul görmüş tanım ve formüller; yasal bir düzenlemeye dayanmaz
- 5520 sayılı Kurumlar Vergisi Kanunu md. 32: kurumlar vergisi oranı %25 (vergi sonrası kâr sütunu için)


---

## Binek araç gider kısıtlaması hesaplama 2026: kira sınırı, ÖTV-KDV, amortisman ve %70 kuralı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/binek-arac-gider-kisitlamasi/`
- Kaynak dosya: `kaynak/hesap/binek-arac.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Kira** `gider = en az(aylık kira, 46.000) × ay`; aşan kira ve ona ait KDV kanunen kabul edilmeyen giderdir; kiraya %70 kuralı uygulanmaz
**ÖTV ve KDV, gider seçeneği** `ilk yıl gider = en az(ÖTV + KDV, 1.200.000)`, aşan kısım KKEG
**Amortisman** faydalı ömür 5 yıl, yıllık %20; ilk yıl kıst: `yıllık × (13 − edinme ayı) ÷ 12`, kalan kısım 6. yılda
**Gider yazılabilen amortisman** `= amortisman × en az(1, sınır ÷ amortismana esas bedel)`; sınır vergiler gider yazıldıysa 1.380.000, maliyete eklendiyse 2.600.000 TL
**İşletme giderleri** `en fazla %70'i gider`; **binek araç MTV'si** tamamı KKEG

### Uyarılar ve sınırlar

Kısıtlamalar; faaliyeti binek otomobil kiralamak veya çeşitli şekillerde işletmek olanlar ile bu araçları kiraya verenlerde uygulanmaz. Binek otomobil alışında ödenen KDV, bu işletmeler dışında indirilemez; bu nedenle araç KDV'yi ÖTV ile birlikte gider veya maliyet unsuru sayar. Kredi faizinin aktifleştirme sonrası kısmı işletme gideri gibi %70 kuralına tabidir. Kısıtlanan giderlere ait KDV'nin indirimi konusunda özelgeleri takip edin. İkinci el alımda ÖTV ve KDV maliyete eklenmiş gibi 2.600.000 TL sınırı uygulanır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 40/1, 40/5, 40/7 ve 68/4-5-7; 5520 sayılı Kurumlar Vergisi Kanunu md. 8 ve 11: binek otomobil kira, gider, ÖTV-KDV ve amortisman sınırları, %70 kuralı
- 332 Seri No.lu Gelir Vergisi Genel Tebliği (RG 31.12.2025): 2026 için aylık kira 46.000 TL, ÖTV+KDV 1.200.000 TL, amortisman 1.380.000 / 2.600.000 TL; 311 Seri No.lu GV Genel Tebliği (uygulama esasları)
- 213 sayılı Vergi Usul Kanunu md. 320 (binek otomobillerde kıst amortisman) ve 333 Sıra No.lu VUK Genel Tebliği (faydalı ömür 5 yıl); 3065 sayılı KDV Kanunu md. 30/b ve 30/d
- Binek otomobil motorlu taşıtlar vergisinin gider yazılamaması: GVK md. 41 ve KVK md. 11 (6745 sayılı Kanunla)


---

## Çek ve senet iskontosu ile yıl sonu reeskont hesaplama (VUK 281)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/cek-senet-iskonto/`
- Kaynak dosya: `kaynak/hesap/cek-senet-iskonto.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Gün** `= vade tarihi − değerleme (kırdırma) tarihi`
**Bankada kırdırma, dış iskonto** `iskonto = tutar × yıllık faiz × gün ÷ 360`; `BSMV = iskonto × %5`; `net = tutar − iskonto − BSMV − masraf`
**Yıl sonu reeskont, iç iskonto** `reeskont = tutar × oran × gün ÷ (36.000 + oran × gün)` (oran yüzde olarak)
**Reeskontta oran** senette faiz yazılıysa o oran; yazılı değilse TCMB'nin reeskont tarihinde geçerli **avans işlemlerinde uygulanan faiz oranı**
**Kayıt** alacak senetlerinde `657 Reeskont Faiz Giderleri / 122 Alacak Senetleri Reeskontu`; borç senetlerinde `322 Borç Senetleri Reeskontu / 647 Reeskont Faiz Gelirleri`; yeni dönemin başında ters kayıtla kapatılır

### Uyarılar ve sınırlar

Reeskont yalnız bilanço esasına göre defter tutanlar için ve senede bağlı alacak/borçlarda uygulanır (vadeli çekler dahil); alacak senetlerine reeskont ayrılmışsa borç senetlerine de ayrılması zorunludur. Senette faiz yoksa kullanılacak TCMB avans faiz oranını reeskont tarihinde TCMB'nin ilan ettiği tablodan kontrol edin; oran yıl içinde değişebilir. Bankada kırdırmada bankanın gün esası, valör ve masrafları sonucu değiştirir; dekont esastır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 213 sayılı Vergi Usul Kanunu md. 281 (alacakların değerlemesi, senetli alacaklarda reeskont) ve md. 285 (borçların değerlemesi, senetli borçlarda reeskont)
- Vergi Usul Kanunu Genel Tebliği (Sıra No. 238): senette faiz oranı yoksa TCMB avans işlemlerinde uygulanan faiz oranının kullanılması
- TCMB, Reeskont ve Avans Faiz Oranları tablosu (tcmb.gov.tr, Para Politikası); 1211 sayılı TCMB Kanunu md. 45
- 6802 sayılı Gider Vergileri Kanunu md. 28–33: banka ve sigorta muameleleri vergisi (iskonto faizi üzerinden %5)
- Tekdüzen Hesap Planı (Muhasebe Sistemi Uygulama Genel Tebliği): 122, 322, 647, 657 hesapları


---

## Çifte vergilendirmeyi önleme anlaşmaları: ülke bazlı stopaj oranları rehberi

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/cifte-vergilendirme-anlasmalari/`
- Kaynak dosya: `kaynak/hesap/cvoa.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır



**Tek oran** (ör. 10): anlaşmanın izin verdiği en yüksek stopaj oranıdır.
**Eşikli oran** (ör. ≥%25: 5 · diğer: 15): şirketin, kâr payını dağıtan şirketteki pay oranı eşiği aşıyorsa düşük oran, aksi hâlde yüksek oran uygulanır.
**Birden fazla oran** (ör. 5 / 15): oran, pay sahipliği, alacaklının türü (banka, devlet kurumu), kredinin niteliği veya ödemenin türüne göre değişir; hangisinin uygulanacağı anlaşma metninden belirlenir.
**İç mevzuat daha düşükse**: anlaşma vergiyi sınırlar, artırmaz. Türkiye'den yapılan kâr payı ödemelerinde iç mevzuat oranı %15 olduğundan anlaşmadaki %20 oranı uygulanmaz, %15 kesilir.

**Türkiye'den yurt dışına ödeme yaparken**
• Anlaşma oranı, yabancı kurumun mukim olduğu ülkenin yetkili makamından alınmış **mukimlik belgesi** ibraz edildiğinde uygulanır (KVK 30/9). Belge yoksa iç mevzuat oranı kesilir.
• Stopaj, ödemeyi izleyen ayın muhtasar ve prim hizmet beyannamesiyle beyan edilir. Net tutar üzerinden anlaşılmışsa brütleştirme gerekir: yurt dışı ödeme stopajı ve gross-up aracı.
• Yurt dışından alınan hizmette sorumlu sıfatıyla KDV, anlaşmadan bağımsız olarak hesaplanır.
**Yurt dışından Türkiye'ye ödeme alırken**
• Karşı ülke, kendi mevzuatına göre ve anlaşmadaki üst sınırı aşmamak üzere stopaj keser. Düşük oran için genellikle şirketinizin Türkiye'de mukim olduğunu gösteren mukimlik belgesi, vergi dairesinden alınarak karşı tarafa verilir.
• Yurt dışında ödenen vergi, o kazanca isabet eden Türk kurumlar vergisini aşmamak üzere Türkiye'deki vergiden mahsup edilir (KVK 33). Mahsup için ödeme belgesi ve vergi makbuzu saklanmalıdır.
**Ticari kazanç ve işyeri**
• Hizmet ve ticari faaliyet kazançları anlaşmalarda kural olarak yalnızca kurumun mukim olduğu ülkede vergilenir; karşı ülkede **işyeri** (şube, büro, şantiye) oluşursa o ülke de vergilendirebilir.
• İnşaat, kurma ve montaj işleri, anlaşmada belirtilen süreyi (anlaşmasına göre çoğunlukla 6 ila 24 ay) aşarsa işyeri sayılır. Süre her anlaşmada farklıdır; proje başlamadan anlaşma metni kontrol edilmelidir. Yurt dışı proje kazancının hesabı için: uluslararası proje kârlılığı aracı.
• Bazı anlaşmalarda teknik hizmet bedelleri için ayrı stopaj maddesi bulunur; bu tabloda yer almaz.

### Uyarılar ve sınırlar

Tablo, anlaşmalarda kâr payı, faiz ve gayrimaddi hak için öngörülen en yüksek oranların özetidir. Devlet kurumlarına, merkez bankalarına ve bazı bankalara yapılan faiz ödemelerinde muafiyetler, anlaşmaların ek protokolleri ve yürürlük tarihleri burada ayrıntılı gösterilmemiştir. Listede yer almayan ülkelerle (ör. Irak, Libya) yürürlükte bir anlaşma bulunup bulunmadığı Gelir İdaresi Başkanlığı'nın güncel listesinden teyit edilmelidir. Rehber bilgilendirme amaçlıdır; uygulamadan önce ilgili anlaşma metni incelenmelidir.

### Kaynaklar

- Gelir İdaresi Başkanlığı, Çifte Vergilendirmeyi Önleme Anlaşmaları: Türkiye'nin sonuçlandırdığı anlaşmaların listesi, anlaşma metinleri ve stopaj oranı tabloları
- PwC Worldwide Tax Summaries, Türkiye: Corporate – Withholding taxes (09.09.2026 tarihinde gözden geçirilmiş oran tablosu)
- 5520 sayılı Kurumlar Vergisi Kanunu md. 30 (dar mükellef kurumlarda stopaj) ve 30/9 (mukimlik belgesi), md. 33 (yurt dışında ödenen vergilerin mahsubu)
- 193 sayılı Gelir Vergisi Kanunu md. 123 (yurt dışında ödenen vergilerin mahsubu, gerçek kişiler)


---

## Gayrimenkul değer artış kazancı vergisi 2026: Yİ-ÜFE endeksleme ve 150.000 TL istisna

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/deger-artis-kazanci/`
- Kaynak dosya: `kaynak/hesap/deger-artis.html`
- Son değişiklik (Git): 2026-12-12

### Nasıl hesaplanır

**Beş yıl şartı** alış tarihinden itibaren beş yıl dolmadan yapılan satış vergilendirilir; miras ve bağışla edinilenlerde değer artışı kazancı doğmaz
**Endeksleme** `artış = satıştan önceki ayın Yİ-ÜFE'si ÷ alıştan önceki ayın Yİ-ÜFE'si − 1`; artış %10 veya üzerindeyse `endekslenmiş maliyet = (alış bedeli + alış giderleri) × endeks oranı`
**Kazanç** `= satış bedeli − endekslenmiş maliyet − satışta üstlenilen giderler`
**Matrah** `= kazanç − istisna` (2026 satışlarında 150.000 TL; 2025'te 120.000 TL; 2027 tutarı ve tarifesi henüz ilan edilmedi; araç 2027 satışlarını resmî değerler açıklanana kadar hesaplamaz)
**Vergi** `= tarife(matrah + diğer gelirler) − tarife(diğer gelirler)`; 2026 tarifesi `190.000'e kadar %15 · 400.000'e kadar %20 · 1.000.000'a kadar %27 · 5.300.000'e kadar %35 · fazlası %40`

### Uyarılar ve sınırlar

Satış bedeli olarak tapuda beyan edilen gerçek bedel esas alınır; emlak vergisi değerinden düşük ya da gerçeği yansıtmayan bedel beyanı harç farkı ve bir kat vergi ziyaı cezasına yol açar. Gayrimenkul alım satımını devamlı yapanların kazancı ticari kazançtır; beş yıl kuralı ve istisna uygulanmaz. Kat karşılığı edinimlerde alış tarihi ve bedelinin tespiti özel kurallara tabidir. Kazanç, satışın yapıldığı yılı izleyen Mart ayında beyan edilir; vergi Mart ve Temmuz'da iki taksitte ödenir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu mükerrer md. 80/6 (iktisap tarihinden itibaren beş yıl içinde elden çıkarılan gayrimenkuller; bedelsiz edinilenler hariç), mükerrer md. 81 (safi kazanç ve Yİ-ÜFE ile endeksleme), md. 103 (tarife)
- 213 sayılı Vergi Usul Kanunu md. 262: maliyet bedeli alış bedeli ile alışa bağlı giderlerin toplamıdır
- Değer artışı kazancı istisnası: 2025 için 120.000 TL, 2026 için 150.000 TL; 2027 tutarı Gelir Vergisi Genel Tebliğiyle ilan edilecek; açıklanana kadar araç 2027 satışlarını hesaplamaz
- Yİ-ÜFE (2003=100): TÜİK; endeks tablosu Kasım 2026 dahil


---

## Kredi erken kapama hesaplama: kalan anapara, erken ödeme ücreti ve faiz tasarrufu

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kredi-erken-kapama/`
- Kaynak dosya: `kaynak/hesap/erken-kapama.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Vergili aylık oran** `iv = aylık faiz × (1 + BSMV + KKDF)`; **taksit** `= kredi × iv ÷ (1 − (1 + iv)−vade)`
**Kalan anapara** (p taksit ödendikten sonra) `= taksit × (1 − (1 + iv)−(vade − p)) ÷ iv`; erken ödemede kalan faiz ve maliyet unsurları indirilir
**TCMB azami erken ödeme ücreti (01.07.2024'ten itibaren kullandırılan sabit faizli TL ticari kredi)** `oran = yıllık bileşik faiz × %5 + kalan ağırlıklı ortalama vade (ay) × %0,20`; `yıllık bileşik faiz = (1 + aylık faiz)12 − 1`; ağırlıklı vade `= Σ(taksit × kalan gün) ÷ Σ taksit ÷ 30`
**Ücret** `= kalan anapara × oran`, üzerine %5 BSMV
**Faiz tasarrufu** `= kalan taksitlerin toplamı − (kalan anapara + ücret)`
**Karşılaştırma** kapama tutarı alternatif getiriyle değerlendirilseydi kalan vadede ulaşacağı tutar ile kalan taksitlerin aynı orana göre gelecekteki değeri

### Uyarılar ve sınırlar

TCMB formülü sabit faizli Türk lirası ticari krediler için bankanın alabileceği **azami** ücrettir; bankanız daha düşük ücret uygulayabilir, değişken faizli ve dövizli kredilerde farklı sınırlar vardır. Bireysel (tüketici ve konut) krediler 6502 sayılı Tüketicinin Korunması Hakkında Kanun'a tabidir; bankanın kapama bilgisini esas alın. Taksitlerin tam ay aralıklarla ödendiği varsayılır; gün esaslı hesapta küçük farklar oluşur. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- TCMB, Bankalarca Ticari Müşterilerden Alınabilecek Ücretlere İlişkin Usul ve Esaslar Hakkında Tebliğ (Sayı: 2020/4) md. 11 ve değişiklikleri (RG 28.06.2024 değişikliği): erken ödemede faiz ve maliyet indirimi; 01.07.2024'ten itibaren kullandırılan sabit faizli TL kredilerde azami ücret = yıllık bileşik faiz × %5 + kalan ağırlıklı ortalama vade (ay) × %0,20 (bankaların yayımladığı tebliğ uygulama örnekleri)
- 6802 sayılı Gider Vergileri Kanunu md. 28–33: BSMV (erken ödeme ücreti ve faiz üzerinden %5)
- 6502 sayılı Tüketicinin Korunması Hakkında Kanun: tüketici ve konut kredilerinde erken ödeme


---

## Faktoring maliyeti hesaplama: net ele geçen tutar ve yıllık maliyet

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/faktoring-maliyeti/`
- Kaynak dosya: `kaynak/hesap/faktoring.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Ön ödeme** `P = fatura tutarı × ön ödeme oranı`
**İskonto faizi** `= P × yıllık faiz × gün ÷ 360` (ön ödemeden peşin düşülür)
**Komisyon** `= fatura tutarı × komisyon oranı`
**BSMV** `= (faiz + komisyon) × %5` · **KKDF** `= faiz × KKDF oranı`
**Bugün net ele geçen** `= P − faiz − komisyon − BSMV − KKDF − diğer masraflar`
**Vade sonunda** borçlu ödediğinde faktoring şirketi kalan `fatura − P` tutarını size öder
**Efektif yıllık maliyet** `= (P ÷ net ele geçen)365 ÷ gün − 1`; basit yıllık oran `= maliyet ÷ net × 365 ÷ gün`
**Kredi karşılaştırması** aynı net tutarı aynı vadede banka kredisiyle bulmanın faiz + BSMV maliyeti

### Uyarılar ve sınırlar

Faktoring şirketlerinin aldığı faiz ve komisyon KDV'ye değil BSMV'ye tabidir; faktoring şirketinin düzenlediği faturadaki tutarlar esastır. Faiz, komisyon ve BSMV işletme için finansman gideridir; şirketin yabancı kaynakları öz kaynağını aşıyorsa finansman gideri kısıtlamasına (KVK md. 11/1-i, GVK md. 41/1-11) tabi olabilir. Rücu hakkı olan faktoringde alacak tahsil edilemezse risk sizde kalır. Oranlar şirketten şirkete ve alacağın borçlusuna göre değişir; araç bilgilendirme amaçlıdır.

### Kaynaklar

- 6361 sayılı Finansal Kiralama, Faktoring, Finansman ve Tasarruf Finansman Şirketleri Kanunu (faktoring işlemi ve faktoring şirketleri)
- 6802 sayılı Gider Vergileri Kanunu md. 28–33: banka ve sigorta muameleleri vergisi; faktoring şirketlerinin lehe aldıkları faiz ve komisyonlar üzerinden genel oran %5
- 3065 sayılı KDV Kanunu md. 17/4-e: BSMV kapsamındaki işlemler KDV'den istisna
- KKDF: 88/12944 sayılı Kaynak Kullanımını Destekleme Fonu Kararı ve oran kararları (sözleşmedeki uygulama esastır)
- 5520 sayılı KVK md. 11/1-i ve 193 sayılı GVK md. 41/1-11: finansman gideri kısıtlaması


---

## Finansal oran analizi: bilanço ve gelir tablosu analizi

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/finansal-oran-analizi/`
- Kaynak dosya: `kaynak/hesap/finansal-oran.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Ortalama tutarlar** önceki dönem girildiyse devir hızlarında dönem başı ve dönem sonu ortalaması, girilmediyse dönem sonu tutarı kullanılır
**Gün hesapları** `365 ÷ devir hızı`; `nakit dönüşüm süresi = alacak tahsil süresi + stokta kalma süresi − borç ödeme süresi`
**FAVÖK** `= brüt kâr − faaliyet giderleri + amortisman`; **net borç** `= finansal borçlar − hazır değerler − menkul kıymetler`
**DuPont** `özkaynak kârlılığı = net kâr marjı × aktif devir hızı × (aktif ÷ özkaynak)`
**Değerlendirme eşikleri** genel kabul görmüş yaklaşık değerlerdir; sektör, iş modeli ve dönemin koşullarına göre değişir

**Özkaynak kârlılığı** `'+yaz(R.nm,'%')+' net kâr marjı × '+F(R.akd,2)+' aktif devir hızı × '+F(R.kat,2)+' finansal kaldıraç = '+yaz(R.roe,'%')+'`

### Uyarılar ve sınırlar

Oranlar girdiğiniz tutarlarla hesaplanır; dönem sonu bilanço tek bir günün fotoğrafıdır. 2023'ten itibaren enflasyon düzeltmesi yapılmış ve yapılmamış tablolar birbiriyle karşılaştırılmamalı; iki dönem de aynı esasla hazırlanmış olmalıdır. Kredi başvurusu, ortaklık ya da yatırım kararlarında oranlar sektör ortalamalarıyla birlikte değerlendirilmelidir. TTK 376 kontrolü yaklaşıktır; Ticaret Bakanlığı tebliğindeki hesaplama esasları ayrıca uygulanmalıdır.

### Kaynaklar

- Muhasebe Sistemi Uygulama Genel Tebliğleri (Tekdüzen Hesap Planı; bilanço ve gelir tablosu)
- 6102 sayılı Türk Ticaret Kanunu md. 376 (sermaye kaybı, borca batıklık) ve Ticaret Bakanlığı'nın 376. madde uygulamasına ilişkin tebliği
- TCMB Sektör Bilançoları: sektör ortalamalarıyla karşılaştırma için


---

## Şirket finansal sağlık testi: likidite, borçluluk, kârlılık ve risk puanı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/finansal-saglik-testi/`
- Kaynak dosya: `kaynak/hesap/finansal-saglik.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Dört başlık, her biri 25 puan** likidite (cari oran, asit-test), borçluluk (yabancı kaynak / aktif, net borç / FAVÖK), kârlılık (FAVÖK marjı, aktif kârlılığı), finansal risk (faiz karşılama, Altman Z'')
**Gösterge puanı** zayıf eşikte 0, iyi eşikte tam puan, arasında doğrusal
**Altman Z''** `6,56 × (işletme sermayesi ÷ aktif) + 3,26 × (birikmiş kârlar ÷ aktif) + 6,72 × (FVÖK ÷ aktif) + 1,05 × (özkaynak ÷ yabancı kaynaklar)`; 2,6 üzeri güvenli bölge, 1,1–2,6 gri bölge, 1,1 altı risk bölgesi
**Derece** `80+ A güçlü · 65–79 B iyi · 50–64 C orta · 35–49 D zayıf · 35 altı E riskli`

### Uyarılar ve sınırlar

Puan, girdiğiniz tek dönemlik tutarlarla hesaplanan genel bir göstergedir; kredi notu veya denetim görüşü değildir. Eşikler genel kabul gören yaklaşık değerlerdir ve sektöre göre değişir; örneğin perakende ve inşaatta borçluluk, hizmet işletmelerinde stok göstergeleri farklı yorumlanır. Enflasyon düzeltmesi yapılmış tablolarla çalışın.

### Kaynaklar

- Altman, E. I. (2005), "An emerging market credit scoring system for corporate bonds", Emerging Markets Review 6(4): Z'' modeli
- Muhasebe Sistemi Uygulama Genel Tebliğleri (Tekdüzen Hesap Planı)
- TCMB Sektör Bilançoları: sektör ortalamalarıyla karşılaştırma için


---

## Finansman gider kısıtlaması hesaplama (KVK 11/1-i, %10 KKEG)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/finansman-gider-kisitlamasi/`
- Kaynak dosya: `kaynak/hesap/finansman-gider.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Aşan kısım** `= yabancı kaynaklar − öz kaynaklar`; öz kaynak sıfır veya negatifse yabancı kaynakların tamamı aşan kısımdır
**Aşan kısım oranı** `= aşan kısım ÷ yabancı kaynaklar`
**Kısıtlamaya tabi gider** `= (finansman giderleri − maliyete eklenen ve örtülü sermaye kısmı) × aşan kısım oranı`
**Kanunen kabul edilmeyen gider** `= kısıtlamaya tabi gider × %10`
**Kısıtlamadan çıkmak için** öz kaynak en az yabancı kaynak kadar olmalı: gereken artış `= aşan kısım`; nakit sermaye artırımı borç kapatmada kullanılırsa `= aşan kısım ÷ 2`

### Uyarılar ve sınırlar

Finansman giderine faiz, komisyon, vade farkı, kâr payı, kur farkı ve benzeri adlar altında yapılan tüm gider ve maliyet unsurları girer; yatırım maliyetine eklenen kısım kısıtlamaya tabi değildir. Finansman gelirleriyle netleştirme ve kur farklarının kapsamı tebliğdeki koşullara bağlıdır; idare ticari borçlara ve alınan avanslara ilişkin kur farklarını da kapsamda görmektedir. Kısıtlama geçici vergi dönemlerinde de uygulanır. Hesaplanan tutar beyannamede kanunen kabul edilmeyen gider olarak matraha eklenir ve ayrıca kâr dağıtımı sayılmaz. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 11/1-i; 193 sayılı Gelir Vergisi Kanunu md. 41/1-9: yabancı kaynakları öz kaynaklarını aşan işletmelerde finansman gider kısıtlaması
- 3490 sayılı Cumhurbaşkanı Kararı: kısıtlama oranı %10 (1.1.2021'den itibaren)
- 1 Seri No.lu Kurumlar Vergisi Genel Tebliği bölüm 11.13 (18 Seri No.lu Tebliğle eklenen uygulama esasları); GİB özelgeleri: karşılaştırmada vergi öncesi bilanço esas alınır


---

## Gecikme zammı, gecikme faizi ve pişmanlık zammı hesaplama (oran değişiklikleriyle, 2026)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/gecikme-zammi-faizi/`
- Kaynak dosya: `kaynak/hesap/gecikme-zammi.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Tam aylar** vade tarihinden başlayarak her ay için `borç × o ayın aylık oranı`; vade ayın son günlerindeyse izleyen ayların son günü esas alınır
**Oranın ay içinde değiştiği ay** `borç × (eski oran × eski günler + yeni oran × yeni günler) ÷ ayın gün sayısı`
**Ay kesri, gecikme zammı** `borç × aylık oran ÷ 30 × gün`; yeni oran yürürlüğe girdiği gün dahil sonraki günlere uygulanır
**Ay kesri, gecikme faizi** dikkate alınmaz; süre vadeden tarhiyatın tahakkuk tarihine (uzlaşmada tutanağın imzalandığı tarihe) kadar sayılır
**Ay kesri, pişmanlık zammı** Kanun "her ay ve kesri için" der: idare kesri bir ay sayar, Danıştay 4. Dairesi gün hesabıyla hesaplanacağına karar vermiştir; seçiminize göre hesaplanır

### Uyarılar ve sınırlar

Gecikme zammı, 6183 sayılı Kanun kapsamındaki vergi ve benzeri amme alacakları içindir; SGK prim borçlarında 5510 sayılı Kanunun 89. maddesindeki ayrı gecikme cezası ve zammı uygulanır. Pişmanlıkla beyan edilen vergi ve zammın beyandan itibaren 15 gün içinde ödenmesi gerekir. Gecikme faizi uygulanan dönem için ayrıca gecikme zammı hesaplanmaz; tahakkuktan sonra ödeme vadesini geçen tutara gecikme zammı işler. Tecil faizi ayrı bir orandır. Hesap 2010 sonrası oranları kapsar; resmî tutar için vergi dairesi hesabı esastır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 6183 sayılı Amme Alacaklarının Tahsil Usulü Hakkında Kanun md. 51: gecikme zammı, ay kesirlerinin günlük hesaplanması
- 213 sayılı Vergi Usul Kanunu md. 112/3 (gecikme faizi, ay kesirleri dikkate alınmaz) ve md. 371 (pişmanlık ve ıslah, "her ay ve kesri için" pişmanlık zammı)
- Gecikme zammı oranları: %1,4 (19.10.2010), %1,6 (30.12.2019), %2,5 (21.07.2022), %3,5 (14.11.2023), %4,5 (21.05.2024), %3,7 (13.11.2025), %3,2 (27.11.2026) Cumhurbaşkanı ve Bakanlar Kurulu kararları
- Danıştay 4. Dairesi E.2013/5168: pişmanlık zammının ay kesirlerine isabet eden kısmının günlük hesaplanması


---

## Şirketimin gerçek vergi yükü: kurumlar vergisi, asgari vergi, KKEG ve diğer vergilerle efektif oran

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/gercek-vergi-yuku/`
- Kaynak dosya: `kaynak/hesap/gercek-vergi-yuku.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Kurumlar vergisi matrahı** `= ticari kâr + KKEG − istisna ve indirimler − geçmiş yıl zararları`
**Asgari kurumlar vergisi matrahı** `= ticari kâr + KKEG − asgari vergide düşülebilen istisnalar − geçmiş yıl zararları`, oran %10; ödenecek vergi ikisinden yüksek olanıdır
**Efektif oran** `= ödenecek kurumlar vergisi ÷ ticari kâr`
**Gerçek toplam vergi yükü** `= (kurumlar vergisi + diğer vergi ve yükler + kâr payı stopajı) ÷ (ticari kâr + diğer vergi ve yükler)`; yani vergiler ödenmeden önceki kazancın devlete giden payı

### Uyarılar ve sınırlar

Asgari kurumlar vergisinde hangi istisna ve indirimlerin düşülebileceği KVK md. 32/C'de sınırlı olarak sayılmıştır; yatırım indirimi gibi kalemler düşülemez. Geçmiş yıl zararlarının asgari vergi matrahından düşülmesini engelleyen tebliğ hükmü Danıştay kararıyla iptal edildiği için araç geçmiş yıl zararlarını her iki hesapta da düşer. Yeni kurulan şirketler ilk üç hesap döneminde asgari vergi hesaplamaz. Teşvik belgeli yatırımlarda indirimli kurumlar vergisi ve geçici vergi mahsubu bu hesabın dışındadır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 6 (safi kurum kazancı), 9 (zarar mahsubu), 11 (kanunen kabul edilmeyen giderler), 32 (%25), 32/C (yurt içi asgari kurumlar vergisi, %10)
- Kurumlar Vergisi Genel Tebliği (Seri No: 23 ve 25) ve Danıştay kararı (25.11.2025, E.2024/5700, K.2025/4831): geçmiş yıl zararları
- 193 sayılı Gelir Vergisi Kanunu md. 94/6-b (kâr payı stopajı %15)


---

## Hizmet ihracatı kazanç indirimi hesaplama 2026: %100 indirim, asgari kurumlar vergisi etkisi (KVK 10/1-ğ, GVK 89/1-13)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/hizmet-ihracati-kazanc-indirimi/`
- Kaynak dosya: `kaynak/hesap/hizmet-ihracati.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**İndirim** `= hizmet ihracatı kazancı × %100` (bedel Türkiye'ye getirilmişse)
**Şirkette hesaplanan vergi** `= (toplam kazanç − indirim) × %25`
**Asgari kurumlar vergisi** `= toplam kazanç × %10`; hizmet ihracatı indirimi bu matrahtan düşülemez
**Ödenecek** `= en yüksek(hesaplanan vergi, asgari vergi)`
**Efektif oran** `= (ödenecek − yalnız yurt içi kazanç olsaydı ödenecek) ÷ hizmet ihracatı kazancı`; %25 oranda yurt içi kazanç hizmet ihracatı kazancının üçte ikisinden azsa asgari vergi devreye girer (`eşik = hizmet kazancı × %10 ÷ (oran − %10)`)
**Şahıs işletmesinde** `tasarruf = tarife(toplam kazanç) − tarife(toplam kazanç − indirim)`; gerçek kişilerde asgari vergi yoktur

### Uyarılar ve sınırlar

İndirim yalnızca Kanunda sayılan hizmetler için geçerlidir: mimarlık, mühendislik, tasarım, yazılım, tıbbi raporlama, muhasebe kaydı tutma, çağrı merkezi, ürün testi, sertifikasyon, veri saklama, veri işleme, veri analizi ile ilgili bakanlığın izin ve denetimindeki eğitim ve sağlık hizmetleri ve belirlenen mesleki eğitim hizmetleri. Genel danışmanlık, reklam yönetimi ve barındırma gibi hizmetler kapsam dışı kalabilir. Hizmetin Türkiye'de yerleşmiş olmayanlara verilmesi, münhasıran yurt dışında yararlanılması, faturanın yurt dışındaki müşteri adına düzenlenmesi, kazancın ayrı izlenmesi ve bedelin beyanname süresine kadar Türkiye'ye getirilmesi gerekir; şirketlerde faaliyetin ana sözleşmede yer alması aranır. Oran, 11257 sayılı Cumhurbaşkanı Kararıyla 1.1.2026'dan itibaren başlayan dönemler için %80'den %100'e çıkarılmıştır. KDV istisnası (KDVK md. 11/1-a) ayrı bir düzenlemedir. Şahıs işletmesi hesabı 2026 ücret dışı gelir tarifesini kullanır, diğer indirimleri ve geçici vergiyi dikkate almaz. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 10/1-ğ ve 193 sayılı Gelir Vergisi Kanunu md. 89/1-13: yurt dışına verilen hizmetlerde kazanç indirimi
- 11257 sayılı Cumhurbaşkanı Kararı (RG 30.04.2026): indirim oranı 1.1.2026'dan itibaren %100
- KVK md. 32/C: hizmet ihracatı indirimi yurt içi asgari kurumlar vergisi matrahından düşülemez
- 1 Seri No.lu Kurumlar Vergisi Genel Tebliği bölüm 10.5; GVK md. 103 (2026 gelir vergisi tarifesi)


---

## Huzur hakkı hesaplama 2026: brütten nete, netten brüte

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/huzur-hakki/`
- Kaynak dosya: `kaynak/hesap/huzur-hakki.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**GV matrahı** `= brüt − SGK işçi payı` (hizmet akdi yoksa SGK kesilmez)
**Hesaplanan GV** `= tarife(önceki kümülatif + bu ay matrah) − tarife(önceki kümülatif)`
**Asgari ücret istisnası** `= tarife(28.075,50 × ay sırası) − tarife(28.075,50 × (ay sırası − 1))`, hesaplanan vergiyi aşamaz (28.075,50 = 33.030 − %15 SGK)
**Damga vergisi** `= (brüt − 33.030) × binde 7,59`; istisna uygulanmıyorsa brütün tamamı üzerinden
**2026 ücret tarifesi** `190.000'e kadar %15 · 400.000'e kadar %20 · 1.500.000'e kadar %27 · 5.300.000'e kadar %35 · fazlası %40`

### Uyarılar ve sınırlar

Huzur hakkı ödenebilmesi için anonim şirkette genel kurul kararı, limited şirkette esas sözleşme veya genel kurul kararı gerekir; tutar ve ödeme şekli kararda belirlenir. Huzur hakkının SGK primine tabi olup olmadığı kişinin sigortalılık durumuna ve hizmet akdi bulunup bulunmadığına göre değişir; somut durumunuzu ayrıca değerlendirin. Kesilen gelir ve damga vergisi muhtasar ve prim hizmet beyannamesiyle beyan edilir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 61 (huzur hakları ücret sayılır), md. 94/1 (tevkifat), md. 103–104 (tarife)
- GVK md. 23/18 ve 488 sayılı Damga Vergisi Kanunu: 7349 sayılı Kanunla getirilen asgari ücret istisnası; birden fazla işverenden ücret alınıyorsa istisna yalnızca en yüksek ücrete uygulanır
- 488 sayılı DVK (1) sayılı tablo IV-1: maaş, ücret ve huzur hakkı ödemelerinde binde 7,59
- GİB özelgeleri: yönetim kurulu üyelerine ödenen huzur haklarında asgari ücret istisnasının uygulanması
- 6102 sayılı Türk Ticaret Kanunu md. 394: yönetim kurulu üyelerine huzur hakkı genel kurul kararıyla ödenir
- 2026 parametreleri: brüt asgari ücret 33.030 TL, SGK prime esas kazanç üst sınırı 297.270 TL


---

## Commercial Invoice, Proforma Invoice ve Packing List hazırlama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/ihracat-belgeleri/`
- Kaynak dosya: `kaynak/hesap/ihracat-belgeleri.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Kalem tutarı** `= miktar × birim fiyat`
**Fatura toplamı** `= kalem tutarları toplamı + navlun + sigorta − indirim`
**Hacim** `= en × boy × yükseklik × kap adedi` (cm girildiyse ÷ 1.000.000, mm girildiyse ÷ 1.000.000.000 ile m³)
**Toplamlar** kap adedi, brüt ve net ağırlık satırlardaki değerlerin toplamıdır; aynı kaba konan kalemlerde kap ve ağırlık yalnız ilk satıra yazılır.
**Menşe beyanı kontrolü** fatura toplamı TCMB kurlarıyla EUR'ya çevrilir; `≤ 6.000 EUR` ise her ihracatçı, üzerindeyse yalnız onaylanmış ihracatçı (yetki numarasıyla) menşe beyanı düzenleyebilir; aksi hâlde EUR.1 dolaşım belgesi alınır.

### Uyarılar ve sınırlar

Bu araç genel bilgilendirme amacıyla hazırlanmıştır. Somut işlemlerde sözleşme hükümleri, ilgili ülke mevzuatı, teslim şekli ve güncel gümrük düzenlemeleri ayrıca değerlendirilmelidir.

Bu araç belge hazırlamaya yardımcı olur; belgelerdeki bilgilerin doğruluğu, GTİP sınıflandırması ve gümrük beyanıyla uyumu düzenleyen firmanın sorumluluğundadır. Ticari faturanın vergi mevzuatı karşısındaki durumu (e-Arşiv / e-Fatura ihracat faturası) ayrıca değerlendirilmelidir.

### Kaynaklar

- 213 sayılı Vergi Usul Kanunu md. 229–231: faturanın tanımı, zorunlu bilgileri ve düzenleme süresi; VUK Genel Tebliği (Sıra No. 509): ihracat faturalarının e-Fatura / e-Arşiv düzenlenmesi
- 3065 sayılı KDV Kanunu md. 11/1-a ve md. 12: ihracat teslimlerinde KDV istisnası ve ihracat teslimi tanımı
- Pan-Avrupa-Akdeniz Tercihli Menşe Kurallarına İlişkin Bölgesel Konvansiyon ve Türkiye'nin serbest ticaret anlaşmalarındaki menşe protokolleri: fatura üzerinde menşe beyanı, 6.000 EUR eşiği, onaylanmış ihracatçı, kümülasyon
- GTİP sınıflandırması: Gümrük Tarife Cetveli (Ticaret Bakanlığı TARA uygulaması)


---

## Incoterms 2020 rehberi: masraf ve risk kimde?

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/incoterms/`
- Kaynak dosya: `kaynak/hesap/incoterms.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**CFR** `= FOB + navlun = 50.000,00 + 2.400,00 = 52.400,00`
**CIF** `= CFR ÷ (1 − 1,1 × prim oranı) = 52.400,00 ÷ 0,9967 = 52.573,49`; prim, CIF bedelinin %110'u üzerinden alındığı için CIF kendi primini de içerir
**Sigorta primi** `= CIF × %110 × %0,30 = 173,49`
Kendi tutarlarınızla hesaplamak için FOB · CFR · CIF kıymet aracını kullanın.

**Kural seçme yardımcısı** taşıma şekli ve beş soruya verdiğiniz cevaplarla (ana navlunu kim öder, risk nerede geçer, sigortayı kim yaptırır, ithalat vergileri ve boşaltma kimde, teslim yeri neresi) Incoterms® 2020 kurallarından birine ulaşır.
**Her taşıma şekli** `EXW · FCA · CPT · CIP · DAP · DPU · DDP`
**Yalnız deniz ve iç su yolu** `FAS · FOB · CFR · CIF`
**Risk ve masraf** tabloları her kural için ICC metnindeki A (satıcı) ve B (alıcı) yükümlülüklerinin özetidir; risk, teslim noktasında alıcıya geçer, masrafın geçtiği nokta (C kurallarında) ondan farklı olabilir.

### Uyarılar ve sınırlar

Bu sayfa Incoterms® 2020 kurallarını genel bilgilendirme amacıyla özetler. Teslim şekli, risk ve masraf paylaşımı; satış sözleşmesi, akreditif şartları ve ilgili mevzuat dikkate alınarak ayrıca değerlendirilmelidir.

### Kaynaklar

- ICC, Incoterms® 2020 — ICC Rules for the Use of Domestic and International Trade Terms (ICC Yayın No. 723E); Incoterms® ICC'nin tescilli markasıdır
- 4458 sayılı Gümrük Kanunu md. 27: ithalatta gümrük kıymetine ithal yerine kadar taşıma ve sigorta giderlerinin eklenmesi
- Incoterms® 2020 CIF ve CIP kuralları A5: asgari %110 teminat; CIF'te Institute Cargo Clauses (C), CIP'te (A); FOB, CFR ve CIF açıklayıcı notları (konteyner yüklerinde FCA, CPT, CIP)
- ICC Tek Tip Uygulamalar (UCP 600) md. 20 ve 28: konşimento ve sigorta belgesinin ibrazı
- Tek Düzen Hesap Planı (1 Sıra No.lu Muhasebe Sistemi Uygulama Genel Tebliği): 760 Pazarlama, Satış ve Dağıtım Giderleri


---

## Türkiye'de iş kurmanın maliyeti: yabancı yatırımcılar için kuruluş, personel, ofis ve vergi

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/turkiyede-is-kurma-maliyeti/`
- Kaynak dosya: `kaynak/hesap/is-kurma-maliyeti.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Nasıl hesaplanır?**
**Rekabet Kurumu payı** `sermaye × 0,0004`
**Kuruluş giderleri** `Rekabet payı + sicil, ilan, oda kaydı ve noter + çeviri ve apostil + kuruluş hizmeti`
**A.Ş. sermayesi** `tescilden önce sermayenin %25'i bankaya yatırılır` (gider değildir)
**Personel** `(Türk + yabancı personel sayısı) × aylık brüt ücret × (1 + işveren SGK oranı) × 12`
**Yıllık işletme** `personel + aylık kira × 12 + aylık muhasebe × 12 + diğer giderler`
**Kurumlar vergisi** `vergi öncesi kâr × %25`
**Kâr payı stopajı** `kâr × 0,75 × dağıtım oranı × stopaj oranı` (anlaşma oranı girilebilir)
**İlk yıl nakit ihtiyacı** `kuruluş + yıllık işletme + vergiler`; döviz karşılıkları TCMB döviz satış kuruyla

### Uyarılar ve sınırlar



### Kaynaklar




---

## İşletme sermayesi ihtiyacı ve nakit dönüşüm süresi hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/isletme-sermayesi-ihtiyaci/`
- Kaynak dosya: `kaynak/hesap/isletme-sermayesi.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Ticari alacaklar** `= yıllık satış × (1 + KDV) ÷ 365 × alacak tahsil süresi`
**Stoklar** `= yıllık satılan malın maliyeti ÷ 365 × stok süresi`
**Ticari borçlar** `= yıllık satılan malın maliyeti × (1 + KDV) ÷ 365 × borç ödeme süresi`
**Net işletme sermayesi ihtiyacı** `= alacaklar + stoklar − ticari borçlar`
**Nakit dönüşüm süresi** `= stok süresi + alacak tahsil süresi − borç ödeme süresi`
**Büyümenin ek nakit ihtiyacı** `= ihtiyaç × satış artışı` (süreler değişmezse ihtiyaç satışla aynı oranda büyür)
**Süreleri kendiniz hesaplamak için** `alacak süresi = ortalama ticari alacak ÷ (KDV dahil satış ÷ 365)`; `stok süresi = ortalama stok ÷ (SMM ÷ 365)`; `borç süresi = ortalama ticari borç ÷ (KDV dahil alış ÷ 365)`

### Uyarılar ve sınırlar

Borç ödeme süresinde alış tutarı yerine satılan malın maliyeti kullanılmıştır; stok seviyesi yıl içinde çok değişiyorsa sapma olabilir. Hizmet işletmelerinde stok süresini sıfır girin; personel ve kira gibi peşin ödenen giderler ayrıca nakit ihtiyacı yaratır. Ortalama tutarları yıl başı ve yıl sonu bilançolarının ortalamasından veya aylık bakiyelerden alın. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- Nakit dönüşüm süresi ve işletme sermayesi ihtiyacı: finansal yönetimde genel kabul görmüş tanım ve formüller; yasal düzenlemeye dayanmaz
- Tekdüzen Hesap Planı: 120 Alıcılar, 121 Alacak Senetleri, 15 Stoklar, 320 Satıcılar, 321 Borç Senetleri hesap grupları
- 3065 sayılı KDV Kanunu md. 28: genel oran %20 (alacak ve borçların KDV dahil tutarı için)


---

## İşsizlik maaşı hesaplama 2026: hak kazanma şartları ve tahmini ödeme

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/issizlik-maasi/`
- Kaynak dosya: `kaynak/hesap/issizlik-maasi.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Şartlar** kendi istek ve kusuru dışında işsiz kalmak; son 120 gün kesintisiz hizmet akdiyle çalışmış olmak; son 3 yılda en az 600 gün işsizlik sigortası primi; 30 gün içinde İŞKUR'a başvurmak
**Süre** `600 gün → 180 gün · 900 gün → 240 gün · 1080 gün → 300 gün`
**Aylık ödenek** `= son 4 ayın ortalama brüt kazancı × %40`, üst sınır `brüt asgari ücretin %80'i = 26.424 TL` (2026)
**Kesinti** yalnızca `binde 7,59 damga vergisi`

### Uyarılar ve sınırlar

Hak kazanma kararını İŞKUR, işverenin SGK'ya bildirdiği işten çıkış koduna göre verir; kod gerçek nedeni yansıtmıyorsa düzeltilmesi gerekir. Kıdem tazminatı almak ödeneğe engel değildir. Ödenek alınırken yeni bir işe girilir, emekli aylığı bağlanır veya İŞKUR'un önerdiği uygun iş ya da eğitim geçerli neden olmadan reddedilirse ödenek kesilir. Ödenek süresince genel sağlık sigortası primi İŞKUR tarafından ödenir. Asgari ücret 2027'de değişirse Ocak 2027'den sonraki aylarda tavan da değişir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 4447 sayılı İşsizlik Sigortası Kanunu md. 48 (başvuru), 50 (hak kazanma, süre ve miktar), 51 (hizmet akdinin sona erme halleri), 52 (kesilme halleri)
- 4857 sayılı İş Kanunu md. 24, 25, 39
- 2026 brüt asgari ücret 33.030 TL; ödenek tavanı brüt 26.424 TL, damga vergisi sonrası 26.223,44 TL; asgari ücretle çalışanda ödenek brüt 13.212 TL, net 13.111,72 TL


---

## İthalat maliyeti hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/ithalat-maliyeti/`
- Kaynak dosya: `kaynak/hesap/ithalat.html`
- Son değişiklik (Git): 2026-12-11

### Nasıl hesaplanır

**Gümrük kıymeti (CIF)** `= (mal bedeli + navlun + sigorta) × kur`
**Gümrük vergisi** `= gümrük kıymeti × GV oranı` · **İGV** `= gümrük kıymeti × İGV oranı`
**ÖTV matrahı** `= gümrük kıymeti + GV + İGV + diğer vergi ve harçlar + beyanname öncesi giderler` (ÖTV ve KDV hariç)
**KDV matrahı** `= gümrük kıymeti + GV + İGV + ÖTV + diğer vergi ve harçlar + beyanname öncesi giderler`
**Toplam maliyet** `= gümrük kıymeti + GV + İGV + ÖTV + harçlar + öncesi ve sonrası giderler`; KDV indirilebiliyorsa maliyete girmez.

### Uyarılar ve sınırlar

Vergi oranları eşyanın GTİP'ine, menşeine ve ithalat rejimine (AB, serbest ticaret anlaşmaları, ek mali yükümlülük, damping) göre değişir. Oranları Ticaret Bakanlığı TARA tarife sorgulama sisteminden ya da gümrük müşavirinizden teyit ederek girin.

Tahmini hesaptır; kesin vergiler gümrük beyannamesinin tescilinde belirlenir. Antrepo, gözetim, ek mali yükümlülük ve ticaret politikası önlemleri ayrıca değerlendirilmelidir.

### Kaynaklar

- 4458 sayılı Gümrük Kanunu md. 27 ve Gümrük Yönetmeliği md. 45/e: giriş yerine kadar nakliye ve sigorta gümrük kıymetine eklenir
- 3065 sayılı KDV Kanunu md. 21: ithalatta matrah; gümrük vergisi matrahı, ithalat sırasında ödenen vergi, resim, harç ve paylar, beyannameye kadar yapılan diğer giderler ve kur farkları
- 4760 sayılı ÖTV Kanunu md. 11: ithalatta ÖTV matrahı KDV Kanununa göre belirlenen matrahtır (ÖTV ve KDV hariç)
- T.C. Ticaret Bakanlığı: gümrük kıymetinin TL'ye çevrilmesinde TCMB döviz satış kuru


---

## Kâr dağıtımı ve temettü vergisi: ortağın eline geçecek net tutar

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kar-dagitimi/`
- Kaynak dosya: `kaynak/hesap/kar-dagitimi.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Birinci tertip yedek akçe** `= (net kâr − geçmiş yıl zararları) × %5`, genel kanuni yedek akçe ödenmiş sermayenin %20'sine ulaşıncaya kadar
**İkinci tertip yedek akçe** pay sahiplerine sermayenin %5'i oranında kâr payı ödendikten sonra `dağıtılacak tutar − sermaye × %5` üzerinden %10; üst sınırı yoktur
**Stopaj** tam mükellef gerçek kişi ve dar mükellef ortaklara `brüt kâr payı × %15` (dar mükellefte anlaşma oranı); tam mükellef kurum ortaklara stopaj yapılmaz
**Yıllık beyan** gerçek kişi ortakta brüt kâr payının yarısı istisnadır; kalan yarısı 400.000 TL'yi aşarsa beyan edilir: `tarife(kâr payı ÷ 2 + diğer gelir) − tarife(diğer gelir) − kesilen stopajın tamamı`; eksi çıkan tutar mahsup veya iade edilir
**2026 tarifesi** `190.000'e kadar %15 · 400.000'e kadar %20 · 1.000.000'a kadar %27 · 5.300.000'e kadar %35 · fazlası %40`

### Uyarılar ve sınırlar

Stopaj, kâr payının nakden ödendiği tarihe bakılmaksızın genel kurulun dağıtım kararı tarihinde doğar ve izleyen ayın muhtasar beyannamesiyle beyan edilir. Kârın sermayeye eklenmesi kâr dağıtımı sayılmaz ve stopaja tabi değildir. Dağıtım, vergi sonrası ticari bilanço kârından yapılır; enflasyon düzeltmesi farkları ve sermaye kaybı (TTK 376) durumu ayrıca değerlendirilmelidir. Örtülü kazanç dağıtımı ve ortaklara verilen borçlar bu hesabın dışındadır. Hesap 2026 yılında yapılan dağıtımlar ve Mart 2027 beyanı içindir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 6102 sayılı Türk Ticaret Kanunu md. 507–523 (kâr payı, yedek akçeler; md. 519 genel kanuni yedek akçe, md. 523 yedek akçeler ayrılmadıkça kâr payı belirlenemez); limited şirketlerde de anonim şirket yedek akçe hükümleri uygulanır
- 193 sayılı Gelir Vergisi Kanunu md. 22/3 (kâr payının yarısı istisna), md. 75/2-1, md. 86/1-c (beyan sınırı, 2026 için 400.000 TL), md. 94/6-b (stopaj), md. 103 (tarife), md. 121 (mahsup ve iade)
- Cumhurbaşkanı Kararı: kâr payı stopajı 22.12.2024'ten itibaren %15
- 5520 sayılı Kurumlar Vergisi Kanunu md. 5/1-a (iştirak kazancı istisnası), md. 30/3 (dar mükelleflere dağıtılan kâr payı)


---

## Kâr marjı ve kâr oranı hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kar-marji/`
- Kaynak dosya: `kaynak/hesap/kar-marji.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Kâr marjı** `= (satış fiyatı − maliyet − satış giderleri) ÷ satış fiyatı`
**Kâr oranı (markup)** `= kâr ÷ maliyet`
**Hedef marjdan fiyat** `= maliyet ÷ (1 − marj − gider oranı)`
**Hedef orandan fiyat** `= maliyet × (1 + oran) ÷ (1 − gider oranı)` — giderler satış fiyatı üzerinden alındığı için
**KDV dahil fiyat** `= satış fiyatı × (1 + KDV oranı)`

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

### Kaynaklar

- Kâr marjı ve kâr oranı (markup) yasal değil, işletme yönetiminde kullanılan hesap tanımlarıdır; hesap KDV hariç tutarlar üzerinden yapılır.
- 3065 sayılı Katma Değer Vergisi Kanunu md. 28 ve 2007/13033 sayılı Karar: genel oran %20, indirimli oranlar %10 ve %1 (7346 sayılı Cumhurbaşkanı Kararı, RG 07.07.2023, yürürlük 10.07.2023)
- KDVK md. 11/1-a ve md. 12: ihracat teslimlerinde KDV istisnası (%0 seçeneği)


---

## KDV tevkifatı hesaplama 2026

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kdv-tevkifati/`
- Kaynak dosya: `kaynak/hesap/kdv-tevkifat.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Hesaplanan KDV** `= matrah × KDV oranı`
**Tevkif edilen KDV** `= hesaplanan KDV × tevkifat oranı` — alıcı tarafından sorumlu sıfatıyla beyan edilip ödenir, aynı dönemde indirim konusu yapılabilir.
**Satıcıya ödenecek KDV** `= hesaplanan KDV − tevkif edilen KDV`
**Sınır:** kısmi tevkifata tabi işlemlerde KDV dahil bedel, VUK 232. maddedeki fatura düzenleme sınırını aşmıyorsa tevkifat uygulanmaz; aşıyorsa tutarın tamamı üzerinden uygulanır. İşlem bedeli bu sınırın altında kalacak şekilde kasıtlı olarak bölünemez.

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Tevkifat oranı ve kapsamı işlemin niteliğine ve alıcıya göre değişir. Listede bulunmayan ya da tereddüt edilen işlemlerde Gelir İdaresi düzenlemelerini kontrol edin veya bir meslek mensubuna danışın.

### Kaynaklar

- KDV Genel Uygulama Tebliği, I/C-2.1.3 Kısmi tevkifat (hizmetler 2.1.3.2, teslimler 2.1.3.3, sınır 2.1.3.4.1)
- VUK Genel Tebliği (Sıra No: 588): 2026 yılı fatura düzenleme sınırı 12.000 TL
- Oran listesi 14.11.2026 itibarıyla derlenmiştir; işlemin kapsamı ve alıcının “belirlenmiş alıcı” olup olmadığı ayrıca değerlendirilmelidir.


---

## Kira geliri vergisi 2026: götürü gider mi, gerçek gider mi?

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kira-geliri-vergisi/`
- Kaynak dosya: `kaynak/hesap/kira-geliri.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Konut istisnası** `58.000 TL`; konut kirası bu tutarı aşmıyorsa ve başka beyan nedeni yoksa beyan gerekmez
**İşyeri beyan sınırı** `işyeri brüt kira + (konut kirası − istisna) > 400.000 TL` ise işyeri kirası da beyan edilir; aşmıyorsa %20 stopaj nihai vergidir
**Götürü gider** `= (beyan edilen hasılat − istisna) × %15`
**Gerçek gider** `indirilecek gider = toplam gider × (hasılat − istisna) ÷ hasılat`; istisnaya isabet eden gider indirilemez
**Vergi** `= tarife(matrah + diğer gelirler) − tarife(diğer gelirler)`; 2026 tarifesi `190.000'e kadar %15 · 400.000'e kadar %20 · 1.000.000'a kadar %27 · 5.300.000'e kadar %35 · fazlası %40`
**Ödenecek** `= vergi − işyeri kirasından kesilen %20 stopaj`; eksi çıkarsa fark mahsup veya iade konusu olur

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Götürü gider yöntemini seçenler iki yıl geçmeden gerçek gider yöntemine dönemez; yöntem tüm taşınmazlar için birlikte seçilir. Hakkını kiraya verenler götürü gider yöntemini kullanamaz. Konut istisnası, beyannamenin süresinde verilmemesi veya eksik beyan halinde kaybedilir. Tevkifatsız işyeri kirası (kiracı stopaj yapmıyorsa) 22.000 TL'yi aşarsa beyan edilir; bu araçta ayrıca hesaplanmaz. Beyannamenin damga vergisi ayrıca ödenir. Hisseli taşınmazlarda her ortak kendi payını ayrı beyan eder ve istisnayı ayrı kullanır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 70 (gayrimenkul sermaye iratları), md. 74 (gerçek giderler; 74/4: konut olarak kiraya verilen bir adet taşınmazın alış bedelinin %5'i, alış yılından itibaren 5 yıl, yalnızca o konutun hasılatından), md. 21 (konut kira istisnası ve yararlanamayanlar), md. 86 (beyan sınırları), md. 94/5-a (%20 stopaj), md. 103 (2026 tarifesi)
- 2026 tutarları: konut istisnası 58.000 TL; tevkifatlı gelirlerde beyan sınırı 400.000 TL; tevkifatsız gelirlerde 22.000 TL; istisnadan yararlanamama sınırı 1.500.000 TL (ücretlerde üçüncü dilim)
- 7566 sayılı Kanun: 1.1.2025'ten itibaren kiraya verilen konutun kredi faizi gider yazılamaz; konut istisnasını daraltan madde kanun metninden çıkarıldı
- GİB, Kira Geliri Elde Eden Mükellefler İçin Vergi Rehberi


---

## Kira stopajı ve brüt–net kira hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kira-stopaj/`
- Kaynak dosya: `kaynak/hesap/kira.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Gerçek kişiden kiralama** `brüt = net ÷ (1 − %20)` · `stopaj = brüt × %20` · `ödenecek = brüt − stopaj`
**KDV mükellefinden kiralama** `KDV = kira × %20` · `ödenecek = kira + KDV`; stopaj yapılmaz
**Kiracının gideri** brüt kira bedelidir; stopaj kiracı tarafından vergi dairesine ödenir

### Uyarılar ve sınırlar

Stopaj, ödemenin yapıldığı ayı izleyen ayın 26'sına kadar muhtasar ve prim hizmet beyannamesiyle beyan edilip ödenir. Gerçek kişinin işletmesine dahil olmayan gayrimenkulün kiralanması KDV'den istisnadır. Kiraya veren gerçek kişi, stopajlı işyeri kira gelirini yıllık beyannameye dahil ettiğinde kesilen stopajı mahsup eder. Kira gelirinde konut istisnası ve beyan sınırları ayrıca değerlendirilmelidir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 94/5-a ve 2009/14592 sayılı Bakanlar Kurulu Kararı: gayrimenkul kira ödemelerinde %20 stopaj
- 3065 sayılı KDV Kanunu md. 17/4-d: işletmeye dahil olmayan gayrimenkullerin kiralanması istisnası
- GVK md. 98: muhtasar beyanname


---

## FOB, CFR ve CIF kıymet hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/fob-cif/`
- Kaynak dosya: `kaynak/hesap/kiymet.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**CFR** `= FOB + navlun`
**Sigorta primi** `= CIF × %110 × prim oranı` (Incoterms 2020: CIF'te asgari teminat sözleşme bedelinin %110'u)
**CIF** `= CFR ÷ (1 − 1,1 × prim oranı)` — prim CIF'in kendisi üzerinden hesaplandığı için
Sigorta tutarı girilirse: `CIF = CFR + sigorta tutarı`
CIF biliniyorsa: `CFR = CIF × (1 − 1,1 × oran)`, `FOB = CFR − navlun`

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Prim oranı, teminat kapsamı ve emtiaya göre değişir; poliçedeki oran esastır.

### Kaynaklar

- ICC Incoterms® 2020, CIF kuralı A5: Institute Cargo Clauses (C) kapsamında, sözleşme bedelinin en az %110'u oranında sigorta
- 4458 sayılı Gümrük Kanunu md. 27 ve Gümrük Yönetmeliği md. 45/e: Türkiye'deki giriş yerine kadar yapılan nakliye ve sigorta giderleri gümrük kıymetine eklenir
- T.C. Ticaret Bakanlığı, Gümrük kıymeti sıkça sorulan sorular: TL'ye çevirmede TCMB döviz satış kuru


---

## CBM ve konteyner doluluğu hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/konteyner/`
- Kaynak dosya: `kaynak/hesap/konteyner.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Hacim:** `boy × en × yükseklik ÷ 1.000.000 × koli adedi`
**Hacim doluluğu:** `toplam hacim ÷ (araç hacmi × kullanım oranı)`
**Gereken adet:** `en büyük(hacim ihtiyacı, toplam ağırlık ÷ azami yük)`, yukarı yuvarlanır.
**Tek araca sığan koli:** izin verilen her yönde `⌊iç boy ÷ koli boyu⌋ × ⌊iç en ÷ koli eni⌋ × ⌊iç yükseklik ÷ koli yüksekliği⌋` hesaplanır, en yüksek sonuç alınır; azami yükü aşmayacak şekilde sınırlanır.

### Uyarılar ve sınırlar

Bu araç planlama amaçlı tahmini hesap yapar. Kesin yükleme planı için taşıyıcı ya da forwarder ile teyit edin.

### Kaynaklar

- ISO 668 / ISO 1496 standart konteyner ölçüleri; iç ölçü ve azami yük taşıyıcı hatlarının yayımladığı tipik değerlerdir.
- Tır ölçüsü: 13,6 m standart tenteli dorse, tipik değerler.


---

## Kredi hesaplama: taksit, faiz, KKDF, BSMV ve ödeme planı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kredi-hesaplama/`
- Kaynak dosya: `kaynak/hesap/kredi.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Vergili aylık oran** `i = aylık faiz × (1 + KKDF + BSMV)` — ör. TL ticari kredide aylık %3 faiz, BSMV %5 ve KKDF %0 ile `%3 × 1,05 = %3,15`
**Eşit taksit** `= kredi × i ÷ (1 − (1 + i)−vade)`
**Taksitten kredi tutarı** `= taksit × (1 − (1 + i)−vade) ÷ i`
**Faiz aylık, anapara vade sonunda** `aylık ödeme = kredi × i`; son ay anapara da ödenir
**Tek ödeme** `vade sonunda = kredi × (1 + i × vade)` — basit faizle
**Yıllık maliyet oranı** `= (1 + r)12 − 1`; r, ele geçen tutar (kredi − tahsis ücreti − masraflar) ile ödemeleri eşitleyen aylık orandır

### Uyarılar ve sınırlar

Araç bilgilendirme amaçlıdır; sonuçlar yaklaşıktır. Bankanın sözleşme öncesi bilgi formu ve ödeme planı esastır. Faiz oranı, vade sınırları, faiz hesaplama yöntemi (rotatif ve spot kredilerde gün esaslı hesap), sigorta ve diğer masraflar bankadan bankaya değişir. Döviz kredilerinde kur değişimi maliyete dahil değildir.

### Kaynaklar

- KKDF: 12.05.1988 tarihli ve 88/12944 sayılı Kaynak Kullanımını Destekleme Fonu Kararı ve sonraki oran kararları
- BSMV: 6802 sayılı Gider Vergileri Kanunu md. 28–33 ve oran kararları; 7491 sayılı Kanun ile adına kayıtlı konutu olmayanların konut kredileri BSMV'den istisna
- Tahsis ücreti: TCMB'nin finansal tüketicilerden alınacak ücretlere ilişkin düzenlemesine göre tüketici kredilerinde kullandırılan anaparanın binde 5'ini aşamaz; vergisi ayrıca eklenir


---

## Kur farkı hesaplama: dövizli alacak, borç ve banka hesaplarının dönem sonu değerlemesi (VUK 280)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kur-farki-hesaplama/`
- Kaynak dosya: `kaynak/hesap/kur-farki.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Değerlenmiş TL** `= döviz tutarı × değerleme günündeki TCMB döviz alış kuru`
**Varlıklarda** (alacak, banka, kasa) `kur farkı = değerlenmiş TL − kayıtlı TL`: artı ise gelir, eksi ise gider
**Borçlarda** `kur farkı = kayıtlı TL − değerlenmiş TL`: kur yükseldiyse gider, düştüyse gelir
**Kayıt** gelirde `ilgili hesap / 646 Kambiyo Kârları`; giderde `656 Kambiyo Zararları / ilgili hesap` (borçta ters yön)
**Vergi etkisi** `= net kur farkı × %25` (kur farkı dönem kazancına girer)

### Uyarılar ve sınırlar

Değerleme, bilanço esasına göre defter tutanlar için dönem sonlarında zorunludur; geçici vergi dönemlerinde de yapılır. Dövizli borçlarda da TCMB döviz alış kuru kullanılır. Bu değerleme kur farkı KDV doğurmaz. Buna karşılık satış bedeli dövizle belirlenmiş bir mal veya hizmetin bedeli sonradan tahsil edildiğinde oluşan kur farkı, satış bedelinde artış sayılır ve satıcının kur farkı faturası düzenlemesi gerekir (KDVK md. 24/c); ihracat bedellerinde ise kur farkı KDV doğurmaz. Yatırımla ilgili dövizli kredilerin kur farkları, yatırım tamamlanana kadar maliyete eklenebilir (VUK md. 280 ve 283). Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 213 sayılı Vergi Usul Kanunu md. 280: yabancı paraların borsa rayici ile değerlemesi; borsa rayici yoksa Hazine ve Maliye Bakanlığınca belirlenen kur (uygulamada TCMB döviz alış kuru)
- VUK md. 281 ve 285: alacak ve borçların değerlemesi
- 3065 sayılı KDV Kanunu md. 24/c: vade farkı, fiyat farkı, kur farkı gibi bedel artışlarının KDV matrahına dahil olması
- 5520 sayılı Kurumlar Vergisi Kanunu md. 32: oran %25
- Tekdüzen Hesap Planı: 646 Kambiyo Kârları, 656 Kambiyo Zararları


---

## TCMB kuru ile döviz çevirme

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kur-donusumu/`
- Kaynak dosya: `kaynak/hesap/kur.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Dönem sonu değerleme** (VUK md. 280): yabancı paralar ve döviz cinsinden alacak ve borçlar için uygulamada TCMB döviz alış kuru kullanılır.
**İthalatta gümrük kıymeti:** gümrük yükümlülüğünün doğduğu tarihteki TCMB döviz satış kuru.
**Döviz cinsinden fatura:** taraflar sözleşmede kuru belirleyebilir; belirlenmemişse uygulamada genellikle fatura tarihindeki TCMB döviz alış kuru kullanılır.

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

### Kaynaklar

- TCMB, gösterge niteliğindeki döviz kurları (today.xml), iş günlerinde ilan edilir
- 213 sayılı VUK md. 280; T.C. Ticaret Bakanlığı gümrük kıymeti sıkça sorulan sorular


---

## Kurumlar vergisi hesaplama 2026: indirimli oranlar, asgari kurumlar vergisi ve mahsup

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/kurumlar-vergisi/`
- Kaynak dosya: `kaynak/hesap/kurumlar-vergisi.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Kurum kazancı** `= ticari bilanço kârı + kanunen kabul edilmeyen giderler`
**Matrah** `= kurum kazancı − istisnalar − geçmiş yıl zararları − diğer indirimler`; zarar ve indirimler kalan kazançla sınırlıdır, iştirak kazancı gibi istisnalar dönem zararı doğurabilir
**Hesaplanan vergi** `= ihracat kısmı × (oran − 5) + üretim kısmı × (oran − 1) + kalan × oran`
**Asgari kurumlar vergisi** `= (kurum kazancı − asgari vergide düşülebilen istisnalar − geçmiş yıl zararları) × %10`
**Beyan edilen vergi** `= en yüksek(hesaplanan vergi, asgari vergi)`
**Ödenecek / iade** `= beyan edilen vergi − geçici vergi − kesinti yoluyla ödenen vergiler`; eksi sonuç mahsup veya iade talebine konu olur

### Uyarılar ve sınırlar

Asgari vergi matrahından yalnızca Kanunun 32/C maddesinde sayılan istisnalar düşülebilir (iştirak kazançları, emisyon primi, teknoloji geliştirme ve serbest bölge, Ar-Ge ve tasarım, korumalı işyeri, transit ticaret, nitelikli hizmet merkezi, İstanbul Finans Merkezi finansal hizmet ihracı gibi); hizmet ihracatı indirimi (10/1-ğ), sponsorluk, bağış ve yatırım indirimi düşülemez. 7577 ve 7582 sayılı Kanunlarla listeye eklenen kalemler 1.7.2026'dan sonra verilecek beyannamelerde, 2026 kazançlarına uygulanır. Geçmiş yıl zararlarının asgari vergi matrahından düşülemeyeceğine ilişkin tebliğ hükmü Danıştay kararıyla iptal edilmiştir; karar kesinleşmemiş olabileceğinden iki seçenek de sunulmuştur. Yeni kurulan şirketler ilk üç hesap döneminde asgari vergi hesaplamaz. Üretim kazancına 1 puan indirim 2026'da sürer; 2027 ve sonraki dönemler için nitelikli üretim kazançlarına %12,5 oranı öngörülmüştür. Teşvik belgeli yatırımlarda indirimli kurumlar vergisi, yurt dışında ödenen vergilerin mahsubu ve bankacılık sektörü özel hükümleri bu hesabın dışındadır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 6 (safi kurum kazancı), 9 (zarar mahsubu), 10 (diğer indirimler), 11 (kanunen kabul edilmeyen giderler), 32/1 (%25, finans kuruluşları %30), 32/7 (ihracat kazancına 5 puan), 32/8 (sanayi sicil belgeli üretim kazancına 1 puan), 32/C (yurt içi asgari kurumlar vergisi %10), 34 (mahsup)
- Kurumlar Vergisi Genel Tebliği Seri No: 23, 25 ve 26 (7577 ve 7582 sayılı Kanunlarla asgari vergi listesine eklenen indirimler)
- Danıştay kararı (25.11.2025, E.2024/5700, K.2025/4831): geçmiş yıl zararları


---

## Leasing mi kredi mi? Finansal kiralama ile banka kredisi karşılaştırması

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/leasing-kredi-karsilastirma/`
- Kaynak dosya: `kaynak/hesap/leasing-kredi.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Leasing** finanse edilen `L = bedel × (1 − peşin kira %)`; aylık kira `= L × i ÷ (1 − (1 + i)−vade)`; her kiraya ve peşin kiraya **malın KDV oranı** eklenir, KDV her ödemede parça parça çıkar ve indirimle geri döner
**Kredi** varlık satıcıya **KDV dahil peşin** ödenir; kredi `K = bedel × (1 − peşinat %)`; vergili aylık oran `iv = i × (1 + BSMV + KKDF)`; taksit `= K × iv ÷ (1 − (1 + iv)−vade)`
**Vergi avantajı** faiz (kredide faiz + BSMV + KKDF) ve masraflar gider yazılır: `kalkan = gider × kurumlar vergisi oranı`, giderin oluştuğu ayda varsayılır. Amortisman her iki yolda aynı bedel üzerinden ayrıldığı için (VUK mük. 290) karşılaştırmayı değiştirmez ve dışarıda bırakılır
**Karşılaştırma** her ayın net nakit çıkışı (ödeme + KDV − KDV iadesi − vergi kalkanı) paranın alternatif maliyetiyle bugüne indirilir: `BD = Σ nakitt ÷ (1 + r)t`; bugünkü değeri düşük olan daha avantajlıdır

### Uyarılar ve sınırlar

Leasing sözleşmelerinde KDV, kiralanan malın tabi olduğu oranda uygulanır; kira ödemelerine yayıldığı için kredide başlangıçta ödenen KDV'ye göre nakit avantajı sağlar. Finansal kiralama sözleşmeleri damga vergisi ve harçtan istisnadır (6361 s. Kanun md. 37). Leasing faizi değişken, kur korumalı veya dövize endeksli olabilir; kur riski bu hesaba dahil değildir. Finansman giderleri, yabancı kaynak öz kaynağı aşıyorsa gider kısıtlamasına tabi olabilir; binek otomobillerde ayrıca gider ve amortisman sınırları vardır (bkz. araç al mı kirala mı aracı). Teklifteki ödeme planı esastır; araç bilgilendirme amaçlıdır.

### Kaynaklar

- 213 sayılı Vergi Usul Kanunu mükerrer md. 290: finansal kiralama işlemlerinde değerleme; kiracı varlığı aktifleştirir, amortisman ayırır, kira ödemelerini anapara ve faiz olarak ayrıştırır
- 6361 sayılı Finansal Kiralama, Faktoring, Finansman ve Tasarruf Finansman Şirketleri Kanunu; md. 37: sözleşmelerin damga vergisi ve harç istisnası
- 3065 sayılı KDV Kanunu md. 28 ve 2007/13033 sayılı Karar: 31.01.2007'den sonraki finansal kiralama sözleşmelerinde kiralanan malın tabi olduğu KDV oranı; genel oran %20 (7346 s. CBK)
- 6802 sayılı Gider Vergileri Kanunu md. 28–33 (BSMV) ve KKDF kararları: TL ticari kredilerde BSMV %5, KKDF %0
- 5520 sayılı KVK md. 8 ve 32: finansman giderlerinin indirimi, kurumlar vergisi oranı %25; KVK md. 11/1-i finansman gideri kısıtlaması


---

## Mevduat faizi net getiri hesaplama: stopaj, bileşik getiri ve reel getiri (2026)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/mevduat-net-getiri/`
- Kaynak dosya: `kaynak/hesap/mevduat.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Brüt faiz** `= anapara × yıllık oran × gün ÷ 365` (bankalar mevduatta basit faiz ve 365 gün esası kullanır)
**Stopaj** `= brüt faiz × stopaj oranı`; **net faiz** `= brüt faiz − stopaj`
**TL mevduat stopajı (2026)** vadesiz ve 6 aya kadar `%17,5` · 1 yıla kadar `%15` · 1 yıldan uzun `%10`; araç 183 güne kadar %17,5, 366 güne kadar %15 uygular
**Yıllık net bileşik getiri** `= (1 + net faiz ÷ anapara)365 ÷ gün − 1` (vade her seferinde aynı oranla yenilenirse)
**Reel net getiri** `= (1 + yıllık net getiri) ÷ (1 + enflasyon) − 1`

### Uyarılar ve sınırlar

Stopaj oranlarını Cumhurbaşkanı belirler ve her an değiştirebilir; geçici 67. maddenin uygulama süresi 31.12.2030'a kadar uzatılmıştır, ancak bu oranların o tarihe kadar sabit kalacağı anlamına gelmez. Oran, hesabın açıldığı veya vadesinin yenilendiği tarihte yürürlükte olan karara göre belirlenir; 09.07.2025'ten önce açılıp vadesi dolmamış hesaplarda eski oranlar vade sonuna kadar uygulanır. Vade gününe göre hangi oranın uygulandığı konusunda bankanın uygulaması esastır. Döviz mevduatında oran döviz cinsine ve vadeye göre farklılaşabilir; alanı elle değiştirebilirsiniz. Tam mükellef kurumların mevduat faizinde kesilen stopaj kurumlar vergisinden mahsup edilir; gerçek kişilerde stopajla vergilendirilmiş mevduat faizi beyan edilmez. Yenileme tablosunda oranın sabit kaldığı varsayılır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu geçici md. 67, özellikle 4. fıkra: mevduat faizlerinde tevkifat; oranların Cumhurbaşkanınca belirlenmesi
- 22.07.2006 tarihli ve 2006/10731 sayılı Bakanlar Kurulu Kararı (RG 23.07.2006, 26237): tevkifat oranları, enflasyona bağlı değişken faizli 1 yıldan uzun vadeli hesaplarda %0
- 08.07.2025 tarihli ve 10041 sayılı Cumhurbaşkanı Kararı (RG 09.07.2025, 32951): TL mevduatta vadesiz ve 6 aya kadar %17,5, 1 yıla kadar %15, 1 yıldan uzun %10
- 27.06.2023 tarihli ve 7332 sayılı Cumhurbaşkanı Kararı (RG 28.06.2023, 32235): döviz tevdiat hesaplarında %25
- 10.12.2025 tarihli ve 10680 sayılı Cumhurbaşkanı Kararı (RG 11.12.2025, 33104): geçici 67. maddenin uygulama süresi 31.12.2030'a kadar uzatıldı
- GVK md. 75/2-7 (menkul sermaye iradı), md. 86/1-c (stopajlı gelirlerde beyan); 5520 sayılı KVK md. 34 (kesinti yoluyla ödenen vergilerin mahsubu)


---

## 12 aylık nakit akış projeksiyonu: tahsilat, ödeme, KDV ve kredi

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/nakit-akis-projeksiyonu/`
- Kaynak dosya: `kaynak/hesap/nakit-akis.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Tahsilat** her ayın satışı KDV dahil tutar üzerinden, seçilen oranlarla aynı ay, 1, 2 ve 3 ay sonra tahsil edilir; mevcut alacaklar girilen süreye eşit dağıtılır
**Alışlar** `satış × alış oranı`, KDV dahil olarak seçilen vadede ödenir
**KDV** `ay içinde hesaplanan KDV − indirilecek KDV` izleyen ayın 28'inde ödenir; eksi çıkarsa sonraki aylara devreder
**Personel** maaş, SGK primi ve muhtasar vergileri dahil toplam maliyet aynı ay içinde nakit çıkışı sayılır
**Ek finansman ihtiyacı** `= en düşük dönem sonu nakit eksiyse mutlak değeri`

### Uyarılar ve sınırlar

Projeksiyon, girdiğiniz varsayımların sonucudur. Satış ve tahsilat tahminlerini temkinli tutun; tahsil edilemeyen alacak, kur değişimi, mevsimsellik ve beklenmeyen giderler için nakit tamponu bırakın. Gerçekleşen rakamları her ay girerek tahmini güncelleyin. Bu araç gelir tablosu üretmez; nakit esasına göre çalışır.

### Kaynaklar

- 3065 sayılı KDV Kanunu md. 41 ve 46; VUK-149/2022-12 sayılı Vergi Usul Kanunu Sirküleri: KDV beyannamesi ve ödemesi dönemi izleyen ayın 28'i (sorumlu sıfatıyla verilen 2 No.lu beyanname için 25'i, VUK-164/2024-2)
- KDVK md. 29/2: indirilemeyen KDV'nin sonraki dönemlere devri
- 193 sayılı Gelir Vergisi Kanunu md. 98: muhtasar ve prim hizmet beyannamesi izleyen ayın 26'sı; 5510 sayılı Kanun md. 88: sigorta primlerinin izleyen ayın sonuna kadar ödenmesi (araç personel maliyetini sadeleştirerek aynı ay nakit çıkışı sayar)
- Tahsilat, alış ve gider varsayımları kullanıcının girdisidir; mevzuattan gelmez.


---

## Örtülü sermaye hesaplama (KVK 12): ortaktan borç, öz sermayenin üç katı, KKEG ve kâr payı stopajı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/ortulu-sermaye/`
- Kaynak dosya: `kaynak/hesap/ortulu-sermaye.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Sınır** `= dönem başı öz sermaye × 3`
**Dikkate alınan borç** `= diğer ilişkili borçlar + ilişkili banka borcu × %50`
**Örtülü sermaye** `= dikkate alınan borç − sınır` (öz sermaye sıfır veya negatifse borcun tamamı)
**Gider yazılamayacak tutar** `= faiz ve kur farkı × örtülü sermaye ÷ dikkate alınan borç`
**Kâr payı stopajı** `= gider yazılamayan tutar × %15` (borç veren gerçek kişi veya dar mükellefse)

### Uyarılar ve sınırlar

Araç, örtülü sermayenin yıl boyunca aynı oranda sürdüğünü varsayan basit bir oranlama yapar; gerçekte faiz, borcun sınırı aştığı süreye ve tutara göre gün gün hesaplanır. Örtülü sermayeye isabet eden faiz hesap dönemi sonunda dağıtılmış kâr payı, dar mükelleflerde ana merkeze aktarılan tutar sayılır; çifte vergilendirmeyi önleme anlaşmaları stopaj oranını düşürebilir. Borç veren taraf, borç alanın vergileri kesinleşip ödendikten sonra düzeltme yapabilir. Örtülü sermaye nedeniyle gider yazılmayan faiz ayrıca finansman gider kısıtlamasına konu edilmez. Mal ve hizmet alımından doğan olağan ticari borçların değerlendirilmesi ve borsa hisseleri için özel kurallar bu hesabın dışındadır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 12 (örtülü sermaye: üç kat sınırı, ilişkili kişi, banka borçlarının %50'si, dağıtılmış kâr payı ve düzeltme) ve md. 11/1-b (örtülü sermaye faiz ve kur farkları gider yazılamaz)
- 193 sayılı Gelir Vergisi Kanunu md. 94/6-b-i ve KVK md. 30/3: kâr payı stopajı; 9286 sayılı Cumhurbaşkanı Kararı (%15)
- 1 Seri No.lu Kurumlar Vergisi Genel Tebliği bölüm 12 (örtülü sermaye uygulama esasları)


---

## Packing list ve taşıma ağırlığı hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/packing-list/`
- Kaynak dosya: `kaynak/hesap/packing-list.html`
- Son değişiklik (Git): 2026-12-11

### Nasıl hesaplanır

**Hacim:** `boy × en × yükseklik ÷ 1.000.000` = m³ (CBM), koli adedi ile çarpılır.
**Ekspres kargo hacimsel ağırlık:** `boy × en × yükseklik ÷ 5.000` (cm/kg). Gerçek ve hacimsel ağırlıktan büyük olan esas alınır.
**Hava kargo:** `m³ × 166,67` (6.000 cm³ = 1 kg). Büyük olan esas alınır.
**Karayolu parsiyel:** `m³ × 333` (seçilen orana göre). Büyük olan esas alınır.
**Deniz yolu LCL:** navlun “W/M” (weight or measurement) birimiyle fiyatlanır: `en büyük(ağırlık ton, hacim m³)`.
**Yurt içi desi:** `boy × en × yükseklik ÷ 3.000`.

### Uyarılar ve sınırlar

Bu araç bilgilendirme amaçlı tahmini hesap yapar; taşıyıcının teklif ve tarife koşulları esastır. Gümrük beyanı ve fatura düzenlemesinde belgelerdeki ölçü ve ağırlıkların fiilî tartım ve ölçümle uyumlu olması gerekir.

### Kaynaklar

- DHL Express, hacimsel ağırlık hesaplama: (U × G × Y) ÷ 5.000, parça başına
- IATA hava kargo kuralları: hacim oranı 6.000 cm³/kg (1:6)
- Deniz yolu parsiyel (LCL) taşımacılıkta W/M uygulaması: 1 m³ = 1.000 kg
- Karayolu parsiyel oranı taşıyıcıya göre 250–333 kg/m³ arasında değişir; teklif koşullarını kontrol edin.


---

## Şirketimden nasıl para çekmeliyim? Ücret, huzur hakkı ve kâr payı karşılaştırması

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/sirketten-para-cekme/`
- Kaynak dosya: `kaynak/hesap/para-cekme.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Ücret ve huzur hakkı** vergi kanunları bakımından ücrettir: şirkette gider yazılır, kurumlar vergisi doğmaz; ortakta `ücret tarifesiyle gelir vergisi − asgari ücret istisnası + binde 7,59 damga vergisi`, 4/a'da ayrıca %15 işçi ve işveren SGK primi
**Kâr payı** `tutar × %25 kurumlar vergisi`, kalan `× %15 stopaj`; kâr payının yarısı 400.000 TL'yi aşarsa beyan edilir ve stopaj mahsup edilir, fazlası iade alınır
**En verimli karma** ücret tutarı 0'dan tamamına kadar taranır, ortağın eline geçen net tutarı en yüksek yapan dağılım seçilir
**2026 ücret tarifesi** `190.000'e kadar %15 · 400.000'e kadar %20 · 1.500.000'e kadar %27 · 5.300.000'e kadar %35 · fazlası %40`

### Uyarılar ve sınırlar

Ücret ödenebilmesi için ortağın şirkette fiilen çalışması ya da müdür olması, huzur hakkı için genel kurul kararı gerekir; tutarın yapılan işe ve emsallerine uygun olması beklenir. Kâr payı, yedek akçeler ayrıldıktan sonra genel kurul kararıyla dağıtılır. Ortağın şirketten borç alması (ortaklar cari hesabı) bu seçeneklere alternatif değildir: emsal faiz hesaplanması gerekir, örtülü kazanç dağıtımı ve anonim şirketlerde TTK md. 358 kapsamında borçlanma yasağı riski doğar. Bağ-Kur primi her seçenekte ayrıca ödenir. Ücret tek işverenden alınıp 5.300.000 TL'yi aşarsa yıllık beyana girer. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 61 (ücret ve huzur hakları), md. 23/18 (asgari ücret istisnası), md. 22/3 ve 86/1-c (kâr payı istisnası ve 400.000 TL beyan sınırı), md. 94 (stopaj), md. 103 ve 104 (tarife)
- 5520 sayılı Kurumlar Vergisi Kanunu md. 32 (%25), md. 13 (örtülü kazanç dağıtımı)
- 488 sayılı Damga Vergisi Kanunu (1) sayılı tablo IV-1 (binde 7,59)
- 6102 sayılı Türk Ticaret Kanunu md. 358 (pay sahiplerinin şirkete borçlanma yasağı), md. 394 (huzur hakkı)
- 2026 SGK işveren oranı: teşviksiz %23,75; imalat dışı 2 puan teşvikle %21,75; imalatta 5 puan teşvikle %18,75


---

## Uluslararası proje kârlılığı: yerel vergiler, proje giderleri ve Türkiye'de kurumlar vergisi

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/uluslararasi-proje-karliligi/`
- Kaynak dosya: `kaynak/hesap/proje-karliligi.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Proje gideri** `C = doğrudan giderler + genel gider payı + beklenmeyen giderler`
**Vergi öncesi kâr** `P = bedel − C − diğer yerel vergiler`
**Yerel vergi, işyeri varsa** `stopaj mahsup ediliyorsa: büyük olanı (stopaj, P × yerel KV); edilmiyorsa: stopaj + P × yerel KV`
**Yerel vergi, işyeri yoksa** `= bedel × yerel stopaj oranı`
**Türkiye'de vergi** `istisna veya indirim varsa 0; yoksa P × %25 − yurt dışında ödenen vergi (en fazla P × %25)`
**Net kâr** `= P − yerel vergiler − Türkiye'de vergi`

**Türkiye tarafında hangi kural?**
• **Yurt dışı inşaat, onarım, montaj ve teknik hizmet**: kazanç Türkiye'de kurumlar vergisinden istisnadır (KVK 5/1-h). Vergi yükü veya transfer şartı yoktur; kazanç genel sonuç hesaplarına aktarılır. Zarar Türkiye'deki kazançtan düşülemez (KVK 5/3), yurt dışında ödenen vergi de mahsup edilemez.
• **Diğer faaliyet, yurt dışında işyeri var**: işyeri kazancı, o ülkede en az %15 vergi yükü taşıyorsa ve Türkiye'ye aktarılırsa istisnadır (KVK 5/1-g). Şartlar sağlanmazsa kazanç %25 ile vergilenir, yurt dışında ödenen vergi Türkiye'deki vergiden mahsup edilir (KVK 33).
• **Diğer faaliyet, işyeri yok**: kazanç Türkiye'de vergilenir; karşı ülkede kesilen stopaj, bu kazanca isabet eden Türk vergisini aşmamak üzere mahsup edilir (KVK 33). Aşan kısım maliyettir.
• **Hizmet ihracatı**: Türkiye'de üretilip yurt dışında kullanılan mimarlık, mühendislik, tasarım, yazılım, muhasebe kaydı, veri işleme, eğitim gibi hizmetlerde 01.01.2026'dan itibaren kazancın %100'ü indirilebilir (KVK 10/1-ğ). Türkiye'de vergi çıkmadığından karşı ülkede kesilen stopaj maliyet olarak kalır.

### Uyarılar ve sınırlar

İşyerinin oluşup oluşmadığı, çifte vergilendirmeyi önleme anlaşmasının ilgili maddesine (inşaat ve montaj işlerinde çoğunlukla 6 ila 12 ay süre şartı) ve proje ülkesinin mevzuatına göre ayrıca belirlenmelidir. Asgari kurumlar vergisi şirket geneli için hesaplanır: KVK 5/1-h ve 10/1-ğ kazançları asgari vergi matrahından indirilebilecekler arasında sayılmamıştır; idare görüşlerinde yurt dışında ödenen vergiye isabet eden kısmın dikkate alınabileceği belirtilmektedir. Yeni kurulan şirketler ilk üç hesap döneminde asgari vergiden muaftır. Kur farkı, yerel KDV ve iade süreleri, kâr transferinde yerel kâr payı stopajı bu araçta yoktur. Araç bilgilendirme amaçlıdır; teklif vermeden önce proje özelinde değerlendirme yapılmalıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 5/1-g (yurt dışı işyeri kazançları), 5/1-h (yurt dışı inşaat, onarım, montaj ve teknik hizmet kazançları), 5/3 (istisna kapsamındaki zararlar)
- KVK md. 10/1-ğ ve 11257 sayılı Cumhurbaşkanı Kararı (RG 30.04.2026): hizmet ihracatında %100 indirim, 01.01.2026'dan itibaren
- KVK md. 32 ve 32/C: kurumlar vergisi oranı %25, yurt içi asgari kurumlar vergisi %10
- KVK md. 33: yurt dışında ödenen vergilerin mahsubu
- Türkiye'nin taraf olduğu çifte vergilendirmeyi önleme anlaşmaları, md. 5 (işyeri) ve md. 7 (ticari kazançlar)


---

## Yurt dışı proje teklif maliyeti hesaplama

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/yurt-disi-proje-teklifi/`
- Kaynak dosya: `kaynak/hesap/proje-teklif.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Doğrudan maliyet (D)** `= ekipman + lojistik + ekip + konaklama + vize + yerel giderler`
**Ekip maliyeti** `= kişi × gün × (günlük işveren maliyeti + harcırah) + kişi × (uçak + vize) + kişi × (gün − 1) × gecelik konaklama`
**Tamponlu maliyet (B)** `= D × (1 + kur tamponu + beklenmeyen gider oranı)`
**Teklif fiyatı (F)** `= B ÷ (1 − marj − karşı ülke vergisi − teminat oranı × komisyon × ay ÷ 12 − finansman oranı × vade ÷ 365)`
Teminat masrafı, karşı ülke vergisi ve finansman maliyeti teklif tutarına bağlı olduğu için fiyatın paydasında yer alır.

### Kaynaklar

- **Karşı ülke vergisi:** Yurt dışında ödenen vergi, belgelendirilirse belirli sınırlar içinde Türkiye’deki kurumlar vergisinden mahsup edilebilir (KVK md. 33). Bu alana yalnızca mahsup edilemeyeceğini düşündüğünüz kısmı girin.
- **Harcırah:** İş seyahati gündeliklerinin, en yüksek devlet memuruna ödenen tutarı aşmayan kısmı gelir vergisinden istisnadır (GVK md. 24/b); aşan kısım ücret olarak vergilenir ve işveren maliyetine eklenmelidir.
- **KDV:** Teklif KDV hariç hesaplanır. Ekipman ihracatı, yurt dışında ifa edilen hizmet ve hizmet ihracatının KDV sonuçları farklıdır; ayrıntı için ilgili yazıya bakabilirsiniz.


---

## Reel faiz hesaplama: enflasyondan arındırılmış getiri ve maliyet

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/reel-faiz/`
- Kaynak dosya: `kaynak/hesap/reel-faiz.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Fisher denklemi** `reel faiz = (1 + nominal faiz) ÷ (1 + enflasyon) − 1`
**Vergi sonrası (yatırım)** `net nominal = nominal × (1 − stopaj)`; `reel = (1 + net nominal) ÷ (1 + enflasyon) − 1`
**Vergi sonrası (kredi)** faiz gider yazıldığında `net maliyet = nominal × (1 − kurumlar vergisi oranı)`; reel maliyet aynı denklemle
**Yaklaşık hesap** `nominal − enflasyon`: düşük oranlarda yakın sonuç verir, yüksek enflasyonda yanıltır
**Dönem sonu alım gücü** `= tutar × (1 + reel)süre`, bugünkü fiyatlarla

### Uyarılar ve sınırlar

Geçmişe dönük hesapta gerçekleşen enflasyonu (TÜİK TÜFE; işletme girdileri için Yİ-ÜFE), ileriye dönük hesapta beklenen enflasyonu kullanın. Mevduat stopaj oranları vadeye göre değişir (bkz. mevduat net getirisi aracı). Kredide vergi avantajı, faizin gider yazılabildiği ve şirketin vergi ödediği durumda geçerlidir. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- Fisher denklemi: nominal faiz, reel faiz ve enflasyon ilişkisi (iktisat ve finans literatüründe genel kabul görmüş tanım)
- TÜİK: Tüketici Fiyat Endeksi (TÜFE) ve Yurt İçi Üretici Fiyat Endeksi (Yİ-ÜFE) aylık bültenleri
- 193 sayılı GVK geçici md. 67 (mevduat stopajı); 5520 sayılı KVK md. 32 (kurumlar vergisi oranı %25)


---

## Şahıs şirketi mi, limited şirket mi? 2026 vergi yükü karşılaştırma

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/sahis-limited-karsilastirma/`
- Kaynak dosya: `kaynak/hesap/sahis-limited.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Şahıs işletmesi** `gelir vergisi = tarife(kâr)`; 2026 tarifesi `190.000'e kadar %15 · 400.000'e kadar %20 · 1.000.000'a kadar %27 · 5.300.000'e kadar %35 · fazlası %40`
**Kâr** `= ciro − giderler − personel maliyeti`; personel maliyeti `= kişi × brüt ücret × (1 + SGK işveren oranı) × 12` ve her iki yapıda aynıdır
**Şahıs · gelir vergisi** `= tarife(kâr − yıllık işletme maliyeti)`
**Limited · kurumlar vergisi** `= (kâr − ortak müdür ücreti − yıllık işletme maliyeti) × %25`
**Kâr payı stopajı** `= dağıtılan kâr × %15`
**Yıllık beyan** ortak başına brüt kâr payının yarısı istisnadır; kalan yarısı 400.000 TL'yi aşarsa beyan edilir: `ek vergi = tarife(kâr payı ÷ 2) − kesilen stopajın tamamı`; sonuç eksiyse fark mahsup veya iade konusu olur
**Ortak müdür ücreti** ücret tarifesiyle vergilenir, asgari ücret istisnası düşülür, 33.030 TL'yi aşan aylık kısım için binde 7,59 damga vergisi

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Karşılaştırma yalnızca vergi yüküne bakar. Bağ-Kur primi her iki yapıda da ödendiği için dahil edilmemiştir. Şahıs işletmesinde işletme sahibi borçlardan sınırsız sorumludur; limited şirkette sorumluluk kural olarak sermaye ile sınırlıdır, ancak ortaklar amme alacakları için 6183 sayılı Kanun md. 35 ve mükerrer 35 uyarınca sorumlu tutulabilir. Kârın şirkette bırakılması stopajı ortadan kaldırmaz, erteler; kâr dağıtıldığında stopaj doğar. Ortakların başka gelirleri, geçmiş yıl zararları, genç girişimci istisnası, ihracat ve üretim kazançlarındaki kurumlar vergisi indirimleri (sanayi sicil belgeli üretim kazancında 2027'den itibaren %12,5) hesaba katılmamıştır. Karar için ayrıca değerlendirme yapın.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 103 (2026 tarifesi), md. 22/3 (kâr payının yarısı istisna), md. 86/1-c ve 2026 için 400.000 TL beyan sınırı, md. 94/6-b-i (kâr payı stopajı), md. 121 (mahsup ve iade)
- 5520 sayılı Kurumlar Vergisi Kanunu md. 32 (%25)
- Cumhurbaşkanı Kararı ile kâr payı stopajı 22.12.2024'ten itibaren %15
- 7582 sayılı Kanun (RG 04.06.2026): sanayi sicil belgeli mükelleflerin üretim kazançlarında 2027'den itibaren %12,5 kurumlar vergisi
- GVK md. 23/18: asgari ücret istisnası


---

## Serbest meslek makbuzu hesaplama 2026: brütten nete, netten brüte, stopaj ve KDV tevkifatı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/serbest-meslek-makbuzu/`
- Kaynak dosya: `kaynak/hesap/serbest-meslek.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Stopaj** `= brüt × %20`; **net ücret** `= brüt − stopaj`
**KDV** `= brüt × KDV oranı`; **tevkif edilen KDV** `= KDV × tevkifat oranı`
**Tahsil edilecek** `= brüt − stopaj + KDV − tevkif edilen KDV`
**Netten brüte** `brüt = net ÷ (1 − stopaj oranı)`
**Tahsil edilecekten brüte** `brüt = tahsilat ÷ (1 − stopaj oranı + KDV oranı × (1 − tevkifat oranı))`

### Uyarılar ve sınırlar

Stopajı ve tevkif edilen KDV'yi hizmeti alan kesip muhtasar ve prim hizmet beyannamesi ile KDV 2 beyannamesinde beyan eder; serbest meslek erbabı kesilen stopajı yıllık gelir vergisinden ve geçici vergiden mahsup eder. Makbuz, hizmet bedelinin tahsil edildiği anda düzenlenir; e-SMM kapsamındaysanız elektronik düzenlenir. Avukatlık ücretinde baro pulu ve benzeri kalemler, yurt dışına verilen hizmetlerde KDV istisnası ve hizmet ihracatı indirimi bu hesabın dışındadır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 193 sayılı Gelir Vergisi Kanunu md. 65 (serbest meslek kazancı), md. 94/2-b (serbest meslek ödemelerinde tevkifat, %20 oranı 2009/14592 sayılı Bakanlar Kurulu kararıyla), md. 236 (serbest meslek makbuzu)
- 213 sayılı Vergi Usul Kanunu md. 236; 509 Sıra No.lu VUK Genel Tebliği (e-Serbest Meslek Makbuzu)
- 3065 sayılı Katma Değer Vergisi Kanunu md. 1, 9 (tevkifat) ve 28 (genel oran %20); KDV Genel Uygulama Tebliği I/C-2.1.3 (kısmi tevkifat uygulaması)


---

## Şirket değerleme: net aktif değer, FAVÖK (EBITDA) çarpanı ve indirgenmiş nakit akışı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/sirket-degerleme/`
- Kaynak dosya: `kaynak/hesap/sirket-degerleme.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Net aktif değer** `= özkaynaklar + piyasa değeri düzeltmeleri`
**Çarpan yöntemi** `özkaynak değeri = FAVÖK × FD/FAVÖK çarpanı − net borç`
**İNA** `firma değeri = Σ SNAt ÷ (1 + i)t + uç değer ÷ (1 + i)5`, `uç değer = SNA5 × (1 + g) ÷ (i − g)`; `özkaynak değeri = firma değeri − net borç`
**İNA aralığı** iskonto oranı ±2 puan ve uç dönem büyüme ±1 puan duyarlılığının en düşük ve en yüksek değeri
**Pay değeri** `= özkaynak değeri × pay oranı`

### Uyarılar ve sınırlar

Bu hesaplama, girilen veriler ve seçilen varsayımlar üzerinden tahmini bir değer aralığı sunar. Resmî değerleme veya bilirkişi raporu niteliği taşımaz. İşlemin türüne ve ilgili mevzuata göre ayrıca değerleme veya uzman incelemesi gerekebilir.

Bu araç bir ön tahmin aracıdır ve değerleme raporu değildir. Sonuç girilen varsayımlara çok duyarlıdır; özellikle iskonto oranı ve uç dönem büyümedeki küçük değişiklikler değeri büyük ölçüde değiştirir. Azınlık payı ve likidite iskontosu, kontrol primi, şarta bağlı borçlar, vergi riskleri ve sektör çarpanlarının güncelliği hesaba katılmamıştır.

### Kaynaklar

- Uluslararası Değerleme Standartları (UDS/IVS 105): pazar, gelir ve maliyet yaklaşımları
- Sermaye Piyasası Kurulu tarafından kabul edilen değerleme standartları
- Ayni sermayenin değerlemesi: 6102 sayılı Türk Ticaret Kanunu md. 343


---

## Şirketim ne kadar eder? Ciro, EBITDA ve sektör çarpanlarıyla değer aralığı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/sirketim-ne-kadar-eder/`
- Kaynak dosya: `kaynak/hesap/sirketim-ne-kadar.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Uygulanan çarpan** `= baz çarpan × (1 − likidite iskontosu) × (1 − ölçek ve ülke iskontosu) × büyüme düzeltmesi`
**Büyüme düzeltmesi** reel büyüme %5'in üzerindeki her puan için +%3, altındaki her puan için −%3; en az 0,80, en çok 1,30
**FAVÖK yöntemi** `firma değeri = FAVÖK × uygulanan çarpan`, aralık ±%15
**Satış yöntemi** `firma değeri = ciro × uygulanan satış çarpanı × (FAVÖK marjınız ÷ sektör faaliyet marjı)`, marj düzeltmesi 0,5–1,5 aralığında; FAVÖK pozitifse ağırlığı %25
**Özkaynak değeri** `= firma değeri − net borç`, ardından pay oranı uygulanır

### Uyarılar ve sınırlar

Bu hesaplama, girilen veriler ve seçilen varsayımlar üzerinden tahmini bir değer aralığı sunar. Resmî değerleme veya bilirkişi raporu niteliği taşımaz. İşlemin türüne ve ilgili mevzuata göre ayrıca değerleme veya uzman incelemesi gerekebilir.

Sonuç bir ön tahmindir, değerleme raporu değildir. Baz çarpanlar ABD'de halka açık şirketlerin Ocak 2026 sektör değerleridir; Türkiye'deki halka açık olmayan, daha küçük ölçekli şirketlere doğrudan uygulanamaz, bu nedenle iskontolar ayarlanabilir bırakılmıştır. Gerçek alım satımlarda müşteri yoğunluğu, ortaklara bağımlılık, kayıt dışılık, vergi riskleri, sözleşmeler ve sektördeki emsal işlemler değeri belirgin biçimde değiştirir.

### Kaynaklar

- Aswath Damodaran, NYU Stern: Enterprise Value Multiples by Sector (US) ve Price and Value to Sales Ratios by Sector (US), Ocak 2026 verisi
- Uluslararası Değerleme Standartları (UDS/IVS 105): pazar yaklaşımı


---

## Tapu harcı hesaplama 2026: alıcı ve satıcı payı, emlak vergisi değeri, döner sermaye

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/tapu-harci/`
- Kaynak dosya: `kaynak/hesap/tapu-harci.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Matrah** `= en yüksek(beyan edilen satış bedeli, emlak vergisi değeri)`
**Alıcı harcı** `= matrah × binde 20`; **satıcı harcı** `= matrah × binde 20`; toplam yük `binde 40 (%4)`
**Tapu müdürlüğüne ödenecek** `= alıcı harcı + satıcı harcı + döner sermaye ücreti`

### Uyarılar ve sınırlar

Bedelin gerçeğe aykırı düşük beyanı, eksik harcın vergi ziyaı cezası ve gecikme faiziyle birlikte hem alıcıdan hem satıcıdan alınmasına yol açar; gerçek bedelin beyanı satıcının değer artış kazancı hesabını da etkiler. 2026'da emlak vergisi değerleri belirgin biçimde arttığından alt sınır yükselmiştir; değeri taşınmazın bulunduğu belediyeden teyit edin. Döner sermaye ücreti il ve taşınmaz türüne göre değişir; tutarı tapu müdürlüğü randevusunda veya Web Tapu'da görürsünüz; araç bu ücreti, uygulamadaki yaygın teamüle göre alıcının payına ekler. Harcı taraflar sözleşmeyle farklı paylaşabilir ama idare karşısında her taraf kendi payından sorumludur. Şirketler, taşınmaz alımında ödedikleri tapu harcını maliyete ekleyebilir veya doğrudan gider yazabilir. Bağış, miras, ipotek ve kat irtifakı gibi işlemlerin harcı farklıdır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 492 sayılı Harçlar Kanunu md. 57 ve 63 (matrah: emlak vergisi değerinden az olmamak üzere beyan edilen devir bedeli) ve (4) sayılı tarife 20/a (satışta devir alan ve devreden için ayrı ayrı binde 20)
- 1319 sayılı Emlak Vergisi Kanunu md. 29 (emlak vergisi değeri)
- 213 sayılı Vergi Usul Kanunu md. 270 (gayrimenkul iktisabında ödenen harçların maliyete eklenmesi veya gider yazılması)


---

## Taşıma şekli karşılaştırma: ekspres, hava, kara, deniz

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/tasima-karsilastirma/`
- Kaynak dosya: `kaynak/hesap/tasima.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Ekspres kargo:** `esas ağırlık = büyük olan (brüt kg, m³ × 200)` · 5.000 cm³ = 1 kg
**Hava kargo:** `esas ağırlık = büyük olan (brüt kg, m³ × 166,67)` · IATA, 6.000 cm³ = 1 kg
**Karayolu parsiyel:** `esas ağırlık = büyük olan (brüt kg, m³ × 333)`
**Deniz yolu LCL:** `navlun birimi (W/M) = büyük olan (ton, m³)`
**Deniz yolu FCL:** `konteyner adedi = büyük olan (m³ ÷ kullanılabilir hacim, kg ÷ azami yük)` · kullanılabilir hacim iç hacmin %85'i
**Navlun:** `büyük olan (esas birim × birim fiyat, asgari ücret) + sabit masraflar`
**Yoldaki stokun finansman maliyeti:** `malın değeri × yıllık oran × transit gün ÷ 365`
**İthalatta navlunun vergi etkisi:** `gümrük vergisi = navlun × GV oranı` · `KDV = (navlun + GV) × KDV oranı`

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Araç, girdiğiniz tekliflere göre karşılaştırma yapar; fiyat önermez. Örnek veriler yalnızca aracın kullanımını göstermek içindir, piyasa fiyatı değildir. Taşıyıcının teklif ve tarife koşulları esastır.

### Kaynaklar

- Türkiye'ye ithalatta varış yerine kadar taşıma ve sigorta giderleri gümrük kıymetine eklenir (Gümrük Kanunu md. 27). Bu nedenle pahalı navlun gümrük vergisini de artırır; gümrük vergisi maliyettir.
- İthalatta ödenen KDV, KDV mükellefi için genellikle indirilebilir; bu nedenle toplam maliyete eklenmez, nakit etkisi olarak ayrı gösterilir.
- Yoldaki malın finansman maliyeti, ödemesi yapılmış ama henüz satılamayan malın bağladığı paranın maliyetidir; hızlı taşımanın yüksek navlununu kısmen telafi eder.
- Hacim bölenleri ve karayolu oranı yaygın uygulamadır; taşıyıcınızın kullandığı oranı teklifte kontrol edin.


---

## Vergi borcu taksitlendirme (72 ay, %18) ve likidite oranı

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/vergi-borcu-taksitlendirme/`
- Kaynak dosya: `kaynak/hesap/vergi-borcu-taksit.html`
- Son değişiklik (Git): 2026-12-04

### Nasıl hesaplanır

**Likidite oranı, bilanço esası** `= (dönen varlıklar − stoklar) ÷ kısa vadeli yabancı kaynaklar`
**Likidite oranı, işletme hesabı esası** `= (kasa + banka + kısa vadeli alacaklar) ÷ kısa vadeli borçlar`
**Taksit süresi** `oran ≥ 0,50 → 48 ay · 0,30 < oran < 0,50 → 60 ay · oran ≤ 0,30 → 72 ay`; defter tutmayanlar 60 ay; KDV en çok 36 ay
**k'ıncı taksitin faizi** `= (borç ÷ taksit sayısı) × %18 × k ÷ 12`
**Toplam faiz** `= borç × %18 × (taksit sayısı + 1) ÷ 24`

### Uyarılar ve sınırlar

Araç ön hesaplama içindir. Hangi tarihli kayıtların esas alınacağını ve oranın tespitini vergi dairesi yapar; başvurudan önce son dönem mizanınız üzerinden kontrol edin. 10 milyon TL'yi aşan borçlarda teminat istenir. Bir takvim yılında en fazla iki taksit, izleyen taksit süresinde ödenirse tecil bozulmaz. Ödeme emrine karşı dava açma süresi tecil başvurusuyla durmaz.

### Kaynaklar

- Tahsilat Genel Tebliği (Seri: B Sıra No: 21), RG 03.12.2026, 33449: %18 tecil faizi, likidite oranına göre 48 / 60 / 72 taksit, KDV 36 taksit, son başvuru 5 Şubat 2027
- Tahsilat İç Genelgesi (Seri No: 2014/1): bilanço ve işletme hesabı esasında likidite oranı formülleri; vergi dairesine olan borcun kısa vadeli borçlara dahil edilmesi
- 6183 sayılı Amme Alacaklarının Tahsil Usulü Hakkında Kanun md. 48
- Ayrıntılı açıklama: Vergi Borçlarına 72 Aya Kadar Taksit, Tecil Faizi %18


---

## Yatırım geri dönüş süresi, net bugünkü değer (NBD) ve iç verim oranı (İVO)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/yatirim-geri-donus-suresi/`
- Kaynak dosya: `kaynak/hesap/yatirim-geri-donus.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Amortisman** `= yatırım ÷ amortisman süresi` (normal yöntem, VUK md. 315)
**Vergi** `= (nakit katkı − amortisman) × kurumlar vergisi oranı`; eksi çıkarsa şirketin diğer kârlarından vergi tasarrufu sayılır
**Vergi sonrası nakit** `= nakit katkı − vergi`; son yıla hurda değerinin vergi sonrası tutarı eklenir
**NBD** `= − yatırım + Σ nakitt ÷ (1 + r)t`; sıfırdan büyükse yatırım beklenen getirinin üzerinde kazandırır
**İVO** NBD'yi sıfır yapan iskonto oranı (sayısal çözümle)
**Geri dönüş süresi** kümülatif nakdin yatırımı karşıladığı yıl, ara yıl doğrusal; **iskontolu** sürede bugünkü değerler kullanılır
**Kârlılık endeksi** `= nakit akışlarının bugünkü değeri ÷ yatırım`

### Uyarılar ve sınırlar

Nakit katkıya yalnız bu yatırımın yarattığı ek gelir ve ek giderleri yazın; finansman (faiz) giderini katkıdan düşmeyin, onun yerine iskonto oranını sermaye maliyetine göre seçin. İşletme sermayesi ihtiyacı, yatırım teşvikleri (yatırım indirimi, KDV istisnası, vergi indirimi), enflasyon düzeltmesi ve yeniden değerleme bu hesapta yoktur. Amortisman süresi için GİB amortisman oranları listesine bakın. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- Net bugünkü değer, iç verim oranı, geri dönüş süresi: yatırım değerlemesinde genel kabul görmüş yöntemler
- 213 sayılı Vergi Usul Kanunu md. 313–315: amortisman, normal amortisman ve oranların Hazine ve Maliye Bakanlığınca belirlenmesi (VUK Genel Tebliğleri amortisman listeleri)
- 5520 sayılı Kurumlar Vergisi Kanunu md. 32: kurumlar vergisi oranı %25


---

## Yeniden değerleme hesaplama (VUK mük. 298/Ç)

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/yeniden-degerleme/`
- Kaynak dosya: `kaynak/hesap/yeniden-degerleme.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Esas tutar** `= maliyet − sonradan eklenen kur farkı ve faiz`; birikmiş amortismandan da bunlara isabet eden kısım düşülür
**Yeni maliyet** `= esas maliyet × (1 + oran)` + kur farkı ve faiz
**Yeni birikmiş amortisman** `= esas birikmiş amortisman × (1 + oran)` + kur farkı ve faize isabet eden amortisman
**Değer artışı (522)** `= (yeni maliyet − yeni birikmiş amortisman) − (maliyet − birikmiş amortisman)`
**2026 amortismanı** `= yeni maliyet × amortisman oranı`, kalan net değeri aşamaz
**Vergi etkisi** `= ek amortisman × vergi oranı`; kalan ömür boyunca toplam ek amortisman değer artışına eşittir

### Kaynaklar

- 213 sayılı VUK mük. md. 298/Ç ve geçici md. 37 (7571 sayılı Kanun, RG 25.12.2025); 537 Sıra No.lu VUK Genel Tebliği; 599 Sıra No.lu VUK Genel Tebliği (2026 oranı %27,83).
- Amortisman hiç ayrılmamış veya eksik ayrılmışsa tebliğe göre tam ayrılmış sayılır; birikmiş amortisman alanına tam ayrılmış tutarı girin.
- Kıymet satılır veya işletmeden çekilirse 522 hesaptaki fon birikmiş amortisman gibi işlem görür; ek amortismanın vergi etkisi satışta geri alınır. Fon dağıtılır veya çekilirse vergilendirilir, sermayeye eklenirse vergilendirilmez.
- Hesap, normal (doğrusal) amortisman yöntemine göre yapılır. Azalan bakiyeler yöntemi ve kısıtlı gider yazılan binek otomobiller için sonuç ayrıca değerlendirilmelidir.


---

## Yıllık izin hakkı hesaplama: kıdem ve yaşa göre izin günü

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/yillik-izin/`
- Kaynak dosya: `kaynak/hesap/yillik-izin.html`
- Son değişiklik (Git): 2026-12-25

### Nasıl hesaplanır

**Hak kazanma** işe başladığı günden itibaren, deneme süresi dahil en az bir yıl çalışan işçi yıllık ücretli izne hak kazanır; her yıl dönümünde yeni izin hakkı doğar
**Süre** `hizmet süresi 1–5 yıl (5 dahil): 14 gün · 5 yıldan fazla 15 yıldan az: 20 gün · 15 yıl ve fazlası: 26 gün`
**Yaş** 18 ve daha küçük ya da 50 ve daha büyük yaştaki işçiye `en az 20 gün`; yaş, hak kazanma tarihine göre değerlendirilir
**Yer altı işleri** `+4 gün`
**Kullanılmayan izin ücreti** `= kalan gün × son brüt ücret ÷ 30`; yalnızca iş sözleşmesi herhangi bir nedenle sona erdiğinde ödenir

### Uyarılar ve sınırlar

Sonuçlar, girdiğiniz veriler üzerinden yapılan genel bilgilendirme amaçlı hesaplamalardır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.

Hafta tatili, ulusal bayram ve genel tatil günleri izin süresinden sayılmaz; izin iş günü üzerinden kullanılır. Kullanılmayan izin ücreti gelir vergisi, damga vergisi ve SGK primine tabidir; araç brüt tutarı gösterir. İzin hakkından vazgeçilemez; çalışma devam ederken kullanılmayan izin paraya çevrilemez. Kullanılmayan izin ücretinde zamanaşımı sözleşmenin sona erdiği tarihten itibaren 5 yıldır. Kalan izin, kullanılan izin kayıtlarına (izin defteri, imzalı izin formları) göre kontrol edilmelidir.

### Kaynaklar

- 4857 sayılı İş Kanunu md. 53 (izin hakkı ve süreleri), 54 (hak kazanma süresinin hesabı), 56 (iznin uygulanması), 57 (izin ücreti), 59 (sözleşme sona erdiğinde izin ücreti)
- Yıllık Ücretli İzin Yönetmeliği
- 7578 sayılı Kanun (RG 01.05.2026) doğum ve babalık izinlerini değiştirmiştir; yıllık izin süreleri değişmemiştir


---

## Yurt dışı ödemelerde stopaj, gross-up ve sorumlu sıfatıyla KDV

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/yurt-disi-odeme-stopaj/`
- Kaynak dosya: `kaynak/hesap/yurt-disi-odeme.html`
- Son değişiklik (Git): 2026-12-03

### Nasıl hesaplanır

**Uygulanacak oran** `s = anlaşma oranı girilmişse o, değilse iç mevzuat oranı`
**Net tutardan brüt (gross-up)** `brüt = net ÷ (1 − s)`
**Stopaj** `= brüt × s` · **Net** `= brüt − stopaj`
**Sorumlu sıfatıyla KDV** `= brüt × KDV oranı` — matrah, stopaj dahil brüt bedeldir; 2 no.lu KDV beyannamesiyle beyan edilir, indirim hakkı varsa aynı dönemde 1 no.lu beyannamede indirilir
**TL karşılığı** `= döviz tutar × kur`

### Uyarılar ve sınırlar

Ödemenin niteliği (serbest meslek, gayrimaddi hak, ticari kazanç) vergilendirmeyi belirler ve her sözleşmede ayrıca değerlendirilmelidir. Anlaşma oranının uygulanması için karşı tarafın mukimlik belgesi alınmalıdır. Stopaj, ödemenin yapıldığı ayı izleyen ayın muhtasar ve prim hizmet beyannamesiyle beyan edilir; TL karşılığında ödeme tarihindeki kur esas alınır. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- 5520 sayılı Kurumlar Vergisi Kanunu md. 30 ve 2009/14594 sayılı Bakanlar Kurulu Kararı ile sonraki oran kararları (kâr payında 9286 sayılı Cumhurbaşkanı Kararı)
- 3065 sayılı KDV Kanunu md. 9: yurt dışından alınan hizmetlerde sorumlu sıfatıyla KDV; md. 21: matrah
- Çifte vergilendirmeyi önleme anlaşmaları: anlaşma oranı, mukimlik belgesi ibrazı şartıyla uygulanır (KVK md. 30/9)
- VUK md. 280: yabancı paraların değerlemesinde TCMB döviz alış kuru


---

## Bugünkü ve gelecekteki değer hesaplama: paranın zaman değeri

- Adres: `https://snsdanismanlik.com.tr/hesaplama-merkezi/bugunku-gelecekteki-deger/`
- Kaynak dosya: `kaynak/hesap/zaman-degeri.html`
- Son değişiklik (Git): 2026-12-05

### Nasıl hesaplanır

**Dönem oranı** `i = yıllık nominal oran ÷ m`, **dönem sayısı** `N = yıl × m` (m: yıldaki dönem sayısı)
**Gelecekteki değer** `GD = BD × (1 + i)N` · **Bugünkü değer** `BD = GD ÷ (1 + i)N`
**Düzenli ödemelerin GD'si** `= ödeme × ((1 + i)N − 1) ÷ i` · **BD'si** `= ödeme × (1 − (1 + i)−N) ÷ i`; dönem başı ödemede sonuç `(1 + i)` ile çarpılır
**Hedef için ödeme** `= hedef × i ÷ ((1 + i)N − 1)`
**Efektif yıllık oran** `= (1 + i)m − 1`

### Uyarılar ve sınırlar

Oranın sabit kaldığı, vergi ve masraf olmadığı varsayılır. Mevduatta stopaj, kredide BSMV/KKDF ayrıca dikkate alınmalıdır (bkz. mevduat ve kredi araçları). Enflasyonun etkisi için reel faiz aracını kullanın. Araç bilgilendirme amaçlıdır.

### Kaynaklar

- Paranın zaman değeri: bileşik faiz, bugünkü değer ve anüite formülleri (finans matematiğinde genel kabul görmüş tanımlar); yasal düzenlemeye dayanmaz

