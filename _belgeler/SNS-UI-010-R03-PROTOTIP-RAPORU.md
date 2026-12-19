# SNS-UI-010-R03 · Signature prototipi (C + A + Finansal Dizin)

> Tarih: 19–20.12.2026 · Talimat: Serdar Bey onayı (19.12.2026 23:15) + ChatGPT şartnamesi `SNS-UI-010-R03-TALIMAT.md` ve referans görseller
> Dal: `taslak/ui010-signature-r03`
> **Yayın onayı değildir.** Canlı siteye hiçbir tasarım değişikliği gönderilmedi; ana dal A1 Plus ile devam ediyor. Yayın ve birleştirme için ayrıca açık onay ve ayrı uygulama emri gerekir.

## 1. Kapsam ve sınırlar

- **Yapılan:** Bütün site için tek tasarım sistemi kuruldu. Kapsamı:
  - ana sayfa (4 dil);
  - üst menü ve mega menüler;
  - Hesaplama Merkezi dizini ve araç iç ekranları;
  - hizmet, uluslararası, hakkımızda ve iletişim sayfaları;
  - yazılar;
  - altbilgi ve WhatsApp düğmesi.
- **Değişmeyen:** Logo SVG'si, metinler, URL'ler, H1, canonical, hreflang, yapılandırılmış veri, sitemap ve llms.txt. Hesap motorları ve `HM.sayi`, 2027 parametreleri, kur ve duyuru botları, Libya içeriği, İthalat 2.0 ve SNS-ILETISIM-001/002 davranışı da değişmedi.
- **Yöntem:** `araclar/ui_signature.py` derlemenin son işleminde, A1 Plus katmanından sonra çalışan ayrı bir görsel katmandır. Yalnız bu dalda etkindir. Kaynak dosyalar:
  - `kaynak/ui/sns-signature.css`: tasarım değişkenleri ve bileşenler;
  - `kaynak/ui/sns-signature.js`;
  - `araclar/ui_signature_ikon.py`;
  - `kaynak/ui/atlas-r03.svg`.
- **Prototip notu:** Şablonlarda satır içi stiller olduğu için bazı kurallar `!important` ile üstüne yazıyor. Yayın uygulamasında bu satır içi stiller şablondan kaldırılıp yalnız bileşen sınıfları bırakılmalı. Bu, bayt ve LCP için de gerekli (bkz. §6).

## 2. Tasarım sistemi

| Kullanım | Renk | Not |
|---|---|---|
| Ana koyu zemin | #171B1A | Giriş alanı, kur bandı, WhatsApp |
| Orman yeşili panel | #0E4B36 | Finansal Dizin paneli, vurgu sonucu, Türkiye |
| SNS yeşili | #1FA86D | Vurgu, aktif durum, birincil düğme zemini. Açık zeminde metin rengi olarak kullanılmıyor (2,78:1) |
| Logonun koyu çubuğu | #2B2F33 | İnce ayırıcılar |
| Açık zemin | #F6F4EF | Okuma alanları, Atlas |
| Nötr taş | #A6A39A | Yalnız süs çizgileri |
| **Eklenen:** açık zeminde yeşil metin | #157A4F | 4,86:1 (AA) |
| **Eklenen:** koyu zeminde yeşil metin | #47D49A | 9,23:1 (AA) |

**Kontrast ölçümleri (WCAG):**
- Beyaz / zemin: 17,4:1
- Metin / açık zemin: 14,5:1
- İkincil metin / açık zemin: 6,2:1
- Beyaz / orman: 10,1:1
- Açık metin / orman: 7,6:1
- Koyu metin / yeşil düğme: 5,6:1
- Giriş kutusu kenarı / beyaz: 3,6:1 (3:1 sınırının üstünde)

**Biçim kuralları:**
- **Yazı tipleri:** Mevcut yerel Fraunces (başlık), Manrope (menü ve form), JetBrains Mono (sonuç rakamları ve tablo sayıları) ve Noto Naskh Arabic (AR/FA) kullanılıyor. Yeni yazı tipi isteği yok.
- **Şekil:** Keskin kenarlar ve ince çizgiler. Yuvarlak kart, gölge ve parıltı kaldırıldı. Portre daire yerine kare kadrajda; görsel kırpılmadı.

## 3. Ekranlar

**Ana sayfa · C / SNS Geometri**
- Siyaha yakın zeminde gerçek H1 duruyor: "Serbest Muhasebeci Mali Müşavirlik Bürosu".
- Altında sayfadaki doğrulanmış unvanla kimlik satırı var: "Serdar Saraç · Serbest Muhasebeci Mali Müşavir".
- Mevcut açıklama, Hesaplama Merkezi / İletişim / WhatsApp bağlantıları ve **Mesleki deneyim** satırı yer alıyor.
- Mesleki deneyim satırı ana sayfada zaten yayımlı dört başlığı (Halka arz süreci, Grup finansal raporlaması, Yurt dışı projeler, Film ve dizi yapımı) hakkımızda bölümüne bağlıyor.
- Sağda logonun beş çubuğunun ritminden türeyen büyük, dolu ve kırpılmış bir kompozisyon var. Bu bir arka plan grafiğidir; logo değişmedi.
- **Hareket:** Çubuklar bir kez yerleşiyor, en fazla 1,02 sn sürüyor ve tekrar etmiyor. `prefers-reduced-motion` açıksa hareket yok; metin ilk anda görünüyor.
- **EN/AR/FA:** Aynı yapı, tam genişlikte. RTL'de geometri sola geçiyor ama S şekli ters çevrilmiyor.

**Uluslararası · A / SNS Atlas**
- **Veri:** Natural Earth 1:50m ülke sınırları (kamu malı), world-atlas@2.0.2 TopoJSON dağıtımı (ISC). Konik eşit alanlı projeksiyon, topojson-simplify ile sadeleştirildi. Üretici: `araclar/ui010_atlas.js`.
- **Görünüm:** Fildişi zeminde ince konturlar; Türkiye orman yeşili. Dokuz pazar numaralı işaretle gösteriliyor. Sağda iki sütunlu dizin ve "ofis/şube/temsilcilik değildir" notu var. Haritada rota veya iş hacmi yok.
- **Bağlantılar:** Bağlantı yalnız yayında rehberi olan ülkeye veriliyor (Libya, TR). Sahte bağlantı yok.
- **Etkileşim:** Listedeki bir öğenin üstüne gelince haritada o ülke vurgulanıyor.
- **RTL ve yükleme:** AR/FA'da metin RTL, harita coğrafyası LTR kalıyor. Harita bölüm görünür olunca yükleniyor; yer tutucunun oranı sabit olduğu için kayma yok.

**Hesaplama Merkezi · Finansal Dizin**
- **Mega menü:**
  - Sol orman yeşili panelde başlık, açıklama, **gerçek araç araması**, "Tümüne git" ve "Sık kullanılanlar" var.
  - Arama, sayfa kataloğundaki 54 aracın ve 12 pratik bilgi kaydının başlık ve kategorisinde Türkçe karakter duyarsız çalışıyor; Enter ilk sonuca gidiyor.
  - Sağda dokuz gerçek kategori 3×3 düz dizinde, özgün ikonlarla. Üstüne gelince ince yeşil zemin, sol çizgi ve ok beliriyor.
  - Escape menüyü kapatıp odağı düğmeye döndürüyor.
- **Dizin sayfası:** Aynı düzen (sol panelde mevcut sayfa araması, sağda 3×3 dizin). Mobilde tek sütunlu tipografik liste.
- **Araç ekranları:**
  - Formlar keskin kenarlı ve 44 px yükseklikte.
  - Sonuç kutularının üstünde koyu çizgi var; vurgulu sonuç orman yeşili.
  - Rakamlar ve tablo sayıları JetBrains Mono, tablo rakamları hizalı.
  - Formül kutusu ve kaynak listesi yeni sisteme uyarlandı.
  - Hesap kodlarına dokunulmadı.

**Yazılar**
- **İçindekiler:** Üç veya daha fazla ara başlığı olan yazılarda başlıklardan otomatik oluşuyor. Geniş ekranda sol sütunda sabit duruyor ve okunan bölümü işaretliyor; dar ekranda metnin başında.
- **Kutular:** Kısaca ve dayanak kutuları editoryal çizgilere çevrildi.

**Hizmetler, hakkımızda, iletişim, altbilgi**
- Aynı sistem uygulandı: keskin kenarlar, ince çizgiler, yeni renkler.
- WhatsApp düğmesi koyu kare biçimde. ILETISIM-001/002 davranışı korunuyor; açık metin numara görünüyor.

## 4. SNS özgün ikon ailesi

- **Çizim:** 48 birimlik tek ızgarada, yalnız dikdörtgen ve çubuklarla çizildi (logodaki S'nin dili).
- **Renk ve dosya:** Üç ton (koyu, orman, SNS yeşili); koyu zeminde açık sürüm. Tek dosya `/tasarim/ikonlar.svg`. Dış ikon CDN yok; kaynak `araclar/ui_signature_ikon.py`.
- **Anlamlar:**
  - Dış ticaret: konteyner blokları
  - Vergi: defter sırtı ve kayıt satırları
  - Finans: kademeli sütunlar
  - Personel: iki figür
  - Şirket: organizasyon blokları
  - Uluslararası: koordinat ızgarası
  - Gayrimenkul: mimari kesit
  - Belge: örtüşen belgeler
  - Pratik: takvim modülleri
- **Boyut karşılaştırması** (16/24/32/40 px, orman zemin, yüksek kontrast) önizleme panosunda. 16 px'de konteyner olukları ve belge satırları seçilemiyor. Bu boyutta ikon yalnız bitişik metinle kullanılmalı; sitedeki en küçük kullanım 26 px.

## 5. Testler

| Test | Sonuç |
|---|---|
| 54 araç dökümü (`hesap_testleri.js`) | Ana dalla **birebir**: 2410 satır, fark 0 |
| Regresyon (`ui010_regresyon.py`) | 120 sayfa, 950 kontrol, **0 hata**. Başlık, açıklama, canonical, hreflang, og, JSON-LD ve H1 aynı. Sitemap, robots ve llms.txt aynı. İç bağlantı kaybı yok. 55 hesap sayfasında satır içi betikler (hesap kodu) birebir, `HM.sayi` sayısı aynı. `kaynak/hesap` ve bot dosyalarında fark yok |
| Etkileşim (`ui010_etkilesim_testi.js`) | 280 kontrol, **0 hata**: 12 sayfa × 360/390/768/1024/1440 px ve %200 büyütme |
| axe (WCAG 2.2 AA, 119 sayfa × 2 görünüm) | {AXE} |
| CLS (yerel, ağ kısıtlı) | Bütün ölçümlerde ≤0,023. AR ilk ziyaret 0,003 (hedef ≤0,02); A1 Plus'ta 0,007 |
| LCP (yerel, ağ kısıtlı) | Masaüstü 0,19–0,30 sn (A1 Plus ile aynı). Mobil ağ kısıtlı: TR 0,72–0,95 sn (A1 0,59–0,61), EN 0,69–0,73 (0,56–0,63), AR 1,10–1,28 (0,90–1,00), FA 1,07–1,09 (0,88–0,90). Hepsi 2,5 sn hedefinin altında, ama A1 Plus'tan **0,15–0,35 sn yavaş** |

**Testlerle ilgili notlar:**
- **Ağ kısıtlı mobil profil:** 1,6 Mbps hız, 150 ms gecikme, 4 kat CPU yavaşlatma.
- **Dış istekler:** Yalnız iletişim sayfasındaki mevcut Google Haritalar gömmesi var (A1 Plus'ta da var); başka dış istek yok.
- **Ölçümlerin niteliği:** Hepsi yerel ölçümdür, saha verisi değildir. Mobil cihazda gerçek kullanıcı ölçümü yapılmadı.
- **A1 Plus'ta bulunan hata:** AR/FA sayfalarında ve hareket azaltma açıkken kur bandı sayfaya 942 px görünmez yatay kaydırma alanı ekliyor. Signature'da düzeltildi (`.fb-pen{contain:paint}`). Canlıya ayrıca tek satırlık düzeltme olarak alınabilir.

## 6. Açık kararlar (Serdar Bey)

1. **Giriş geometrisi:** Logonun beş çubuğu büyük ölçekte gösterildi; S okunur kalıyor. Daha soyut bir parça (yalnız üst, orta ve sağ çubuk) mı tercih edilir?
2. **Mobil hız:** LCP A1 Plus'tan 0,15–0,35 sn yavaş. Önerim: yayın uygulamasında şablonlardaki satır içi stilleri kaldırıp CSS'i yarıya indirmek. Gerekirse giriş geometrisi mobilde daha küçük çizilebilir.
3. **Ana sayfadaki diğer bölümler:** Güncel, Hizmet alanları ve Hakkımızda özeti şu an yeni renk ve köşelerle, ama A1 Plus düzeninde. Bu bölümlerin de editoryal liste düzenine çevrilmesi istenir mi?
4. **Atlas işaretleri:** Haritada numara mı (şu an), ülke adı mı gösterilsin? Mobilde adlar çakışabildiği için numara öneriyorum.
5. **WhatsApp düğmesi:** Kare biçim mi, A1 Plus'taki yuvarlak mı?
6. **Kur bandı hatası:** A1 Plus RTL taşma düzeltmesi tasarımdan bağımsız olarak şimdi canlıya alınsın mı?

## 7. Dosyalar

- **Önizleme:** Özel artifact (çalışan sayfalar, A1 Plus ↔ Signature yan yana, 1440/1024/768/390/360 px).
- **Paket:** `28-SNS-UI-010-R03-PROTOTIP.zip`
  - 32 yan yana karşılaştırma ekranı;
  - A1 Plus ve Signature ekranlarının tamamı;
  - 20 sn hareket videosu;
  - bu rapor ve test kayıtları.
- **Betikler:**
  - `araclar/ui_signature.py`
  - `araclar/ui_signature_ikon.py`
  - `araclar/ui010_atlas.js`
  - `araclar/ui010_ekran.js`
  - `araclar/ui010_regresyon.py`
  - `araclar/ui010_etkilesim_testi.js`
  - `araclar/ui010_onizleme.py`
  - `araclar/ui010_pano.py`
