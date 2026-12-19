# SNS-D011 · 2027 mevzuat geçişi: parametre envanteri ve mimari öneri

> Açılış: 12.12.2026 (SNS-MASTER-R07 madde 2). Durum: **envanter tamam; O-4 (`deger-artis` 2027 tahmini) 12.12.2026'da uygulandı; mimari ertelendi.**
> 19.12.2026 kontrolü: resmî ilan edilen tek 2027 girdisi 2026 yeniden değerleme oranı %27,83 (599 Sıra No.lu VUK Genel Tebliği, RG 24.11.2026/33440). Gelir vergisi tarifesi, asgari ücret, SGK sınırları, harç/damga/MTV tutarları ve diğer yıllık hadler ilan edilmedi (ayrıntı `SNS-MASTER-R08-DURUM-RAPORU.md` §6).
> Kural: henüz açıklanmamış 2027 değerleri tahmin edilerek yayımlanmaz. 2027 değeri resmî kaynakta (Resmî Gazete, GİB/SGK duyurusu, tebliğ) yayımlanınca ilgili satır güncellenir.
> Makine tarafından okunabilir liste: `_belgeler/mevzuat-2027-parametre-envanteri.csv` (bu dosyayla aynı P kodları).
> Yöntem: 54 aracın `kaynak/hesap/*.html` dosyalarındaki sabitler (`var …=` satırları, varsayılan değerler, seçim listeleri), formül ve not metinleri ve kaynak listeleri tek tek okundu; `kaynak/bulten/_tablolar-2026.html`, `kaynak/tek-sayfa.html` (Pratik bilgiler) ve yazılar tarandı.

## 1. Özet

| Ölçü | Sonuç |
|---|---|
| İncelenen araç | 54 (`kaynak/hesap/*.html`; `index.html`, `_ortak.js`, `_ortak.css` hariç) |
| Her yıl değişen (ilan edilen veya tarihli) değer içeren araç | 20 |
| Yalnız kanun/karar ile sabit oran içeren araç | 24 |
| Mevzuat parametresi içermeyen araç | 10 |
| Envanterdeki parametre | 38 (P-01…P-38) |
| Her yıl yeniden ilan edilen (Y; 2027 değeri beklenecek) | 17 |
| Kanun/karar ile sabit, değişirse güncellenecek (S) | 14 |
| Tarihli oran listesi (T; yeni satır eklenerek güncellenir) | 2 |
| Arayüz yılı / veri tazeliği (A) | 5 |
| Aynı değerin birden çok dosyada elle yazıldığı parametre | 19 (en çok: kurumlar vergisi oranı → 15 araç; KDV oranları → 12; kâr payı stopajı %15 → 7; ücret dışı tarife → 6) |
| 2027 geçişinde güncellenecek TR/EN/AR/FA yazı ve sayfa | 15 (§4) |

**Öncelikli bulgu (onaya):** `deger-artis` aracı 2027 satışları için **tahmini 190.000 TL istisna** kullanıyor ve 2027 tarifesi yokken 2026 tarifesine düşüyor (`IST={…2027:190000}/* 2027: tahmini */`, `TR[yil]||TR[2026]`). Araç sonucu "tahmini" diye etiketliyor; yine de R07 kuralına ("henüz açıklanmamış 2027 değerlerini tahmin ederek yayımlama") aykırı. Öneri: 2027 tutarı ilan edilene kadar 2027 satışlarında istisna ve tarife alanı "ilan edilmedi" uyarısıyla kullanıcı girdisi olsun ya da hesap yapılmasın. **Değişiklik yapılmadı, onay bekliyor.** → *Güncelleme 19.12.2026: O-4 olarak 12.12.2026'da uygulandı (`7e20431`); 2027 satışı "Hesaplanamıyor", tarifesi bulunmayan yılda 2026 tarifesi kullanıldığı açıkça belirtiliyor.*

## 2. Parametre envanteri

Durum sütunu: **Y** = her yıl ilan edilir (2027 değeri beklenecek) · **S** = kanun/karar ile sabit, değişiklik izlenir · **T** = tarihli oran listesi · **A** = arayüz yılı veya veri tazeliği.

| Kod | Parametre (2026 değeri) | Dayanak (araçta yazılı olan) | Kaynak dosya(lar) ve değişken | Etkilenen araç | Durum | 2027 notu |
|---|---|---|---|---|---|---|
| P-01 | Gelir vergisi tarifesi, ücret dışı: 190.000 / 400.000 / 1.000.000 / 5.300.000; %15–40 | GVK md. 103 | `deger-artis` TR[2025], TR[2026]; `hizmet-ihracati` TAR; `kar-dagitimi` D; `kira-geliri` D; `para-cekme` DD; `sahis-limited` DD; `bulten/_tablolar-2026`; `tek-sayfa` (Pratik bilgiler) | deger-artis, hizmet-ihracati, kar-dagitimi, kira-geliri, para-cekme, sahis-limited | Y | Yıl sonu GVK genel tebliğiyle ilan edilir; 2026 satırı korunmalı (geçmiş yıl hesapları) |
| P-02 | Gelir vergisi tarifesi, ücret: 190.000 / 400.000 / 1.500.000 / 5.300.000 | GVK md. 103 | `huzur-hakki` D; `para-cekme` DU; `sahis-limited` DU; `_tablolar-2026`; `tek-sayfa` | huzur-hakki, para-cekme, sahis-limited | Y | P-01 ile birlikte |
| P-03 | Brüt asgari ücret 33.030 TL (istisna matrahı 28.075,50 TL) | GVK md. 23/18, DVK; asgari ücret tespit kararı | `huzur-hakki` ASG; `issizlik-maasi` ASG; `para-cekme` ASG; `sahis-limited` ASG ve `s-pu` varsayılanı; `is-kurma-maliyeti` `k-ucr` varsayılanı; `tek-sayfa` (Ücret ve SGK 2026) | huzur-hakki, issizlik-maasi, para-cekme, sahis-limited, is-kurma-maliyeti | Y | Asgari Ücret Tespit Komisyonu kararı RG'de yayımlanınca; ödenek tavanı (P-37) ve SGK istisnaları (P-27) buna bağlı |
| P-04 | SGK prime esas kazanç üst sınırı 297.270 TL/ay | 5510 sayılı Kanun md. 82 (araçta "SGK tavanı") | `huzur-hakki` TAVAN; `issizlik-maasi` PEK; `para-cekme` TAV (×12) | huzur-hakki, issizlik-maasi, para-cekme | Y | Asgari ücrete bağlı; yılda iki kez değişebilir (asgari ücret ara zammı) |
| P-05 | SGK işçi payı %15 (%14 + %1 işsizlik) | 5510 / 4447 | `huzur-hakki` SGK; `para-cekme` 0.15 | huzur-hakki, para-cekme | S | — |
| P-06 | SGK işveren oranı: teşviksiz %23,75; imalat dışı 2 puan %21,75; imalat 5 puan %18,75 | 5510 md. 81 ve teşvik düzenlemesi | `para-cekme` `p-sr` varsayılanı ve not; `sahis-limited` `s-sgk` listesi; `is-kurma-maliyeti` `k-sgk` listesi (yalnız 21,75 ve 23,75) | para-cekme, sahis-limited, is-kurma-maliyeti | Y | Teşvik puanı yıl başında kontrol edilecek; `is-kurma-maliyeti` listesinde %18,75 seçeneği yok (tutarlılık notu) |
| P-07 | Binek otomobil: kira 46.000 TL/ay; ÖTV+KDV 1.200.000; amortisman 1.380.000 / 2.600.000; %70 kuralı | GVK md. 40/5, 68; KVK md. 11; 332 Seri No.lu GV Genel Tebliği (RG 31.12.2025) | `amortisman` SIN; `arac-al-kirala` KIRA, OKG, AL1, AL2, KS; `binek-arac` aynı sabitler; `_tablolar-2026`; `tek-sayfa` | amortisman, arac-al-kirala, binek-arac | Y | Yıl sonu GV genel tebliği; iktisap/kiralama yılına göre değer seçilmeli (geçmiş yıl araçları) |
| P-08 | Değer artışı kazancı istisnası: 2025 120.000; 2026 150.000 (2027 tahmini 12.12.2026'da kaldırıldı, O-4 `7e20431`; 2027 satışı ilan edilene kadar "Hesaplanamıyor") | GVK mük. md. 80, 81; md. 123/2 | `deger-artis` IST | deger-artis | Y | 2027 tutarı GV Genel Tebliği ile ilan edilince eklenecek |
| P-09 | Yİ-ÜFE aylık endeks tablosu (2019–Kasım 2026) | TÜİK; GVK mük. md. 81 | `deger-artis` U | deger-artis | A | Her ay TÜİK bülteniyle bir satır eklenir; yıl geçişi ayrıca etkilemez |
| P-10 | Beyan sınırı (kâr payı / tevkifatlı gelir) 400.000 TL | GVK md. 86/1-c | `kar-dagitimi` BS; `kira-geliri` BS; `para-cekme` BS; `sahis-limited` BS | kar-dagitimi, kira-geliri, para-cekme, sahis-limited | Y | Yıllık genel tebliğ |
| P-11 | Konut kira geliri istisnası 58.000 TL | GVK md. 21 | `kira-geliri` IST | kira-geliri | Y | Yıllık genel tebliğ |
| P-12 | Tevkifatsız gelirlerde beyan sınırı 22.000 TL | GVK md. 86 | `kira-geliri` BS0 | kira-geliri | Y | Yıllık genel tebliğ |
| P-13 | Konut istisnasından yararlanamama sınırı 1.500.000 TL (ücret tarifesi 3. dilim) | GVK md. 21 | `kira-geliri` (not metni) | kira-geliri | Y | P-02'den türer; ayrı sabit değil, tarifeden okunmalı |
| P-14 | KDV tevkifatı uygulama sınırı 12.000 TL | VUK Genel Tebliği (Sıra No: 588), KDV GUT I/C-2.1.3.4.1 | `kdv-tevkifat` `t-sinir` varsayılanı ve kaynak notu | kdv-tevkifat | Y | VUK md. 232 fatura sınırına bağlı; yeniden değerleme ile değişir |
| P-15 | Yeniden değerleme oranı %27,83 (2026 yılı; RG 24.11.2026/33440; 2027'de uygulanacak maktu had, ceza ve harçlara esas) | VUK mük. md. 298/Ç; 599 Sıra No.lu VUK Genel Tebliği | `yeniden-degerleme` `r-oran` varsayılanı; `deger-artis` kaynak notu (191.745 TL hesabı) | yeniden-degerleme, deger-artis | Y | 2027 oranı ilan edilince; geçmiş yıl değerlemesi için yıl seçimi gerekir |
| P-16 | Gecikme zammı (ve gecikme faizi, pişmanlık zammı) oranları: … %3,7 (13.11.2025), %3,2 (27.11.2026) | 6183 md. 51; VUK md. 112, 371; CBK'lar | `gecikme-zammi` R (tarihli liste) | gecikme-zammi | T | Yeni karar çıkınca listeye satır eklenir; mevcut yapı geçmişi koruyor (örnek mimari) |
| P-17 | Tecil faizi %18, 48/60/72 taksit, son başvuru 5 Şubat 2027 | Tahsilat Genel Tebliği (Seri: B Sıra No: 21), RG 03.12.2026 | `vergi-borcu-taksit` `l-fz` varsayılanı, `y=2027` sabiti, metinler | vergi-borcu-taksit | A | Olaya bağlı düzenleme; 05.02.2027'den sonra "başvuru süresi doldu" notu gerekir |
| P-18 | Mevduat stopajı: TL vadesiz ve 6 aya kadar %17,5; 1 yıla kadar %15; 1 yıldan uzun %10; DTH %25; enflasyona bağlı 1 yıldan uzun %0 | GVK geçici md. 67; CBK 10041 (RG 09.07.2025); CBK 7332; BKK 2006/10731; CBK 10680 (süre 31.12.2030) | `mevduat` `oto()` | mevduat | T | Karar tarihine göre seçilmeli (hesap açılış tarihi); şu an tek set |
| P-19 | Kâr payı stopajı %15 | GVK md. 94/6-b; CBK 9286 (22.12.2024'ten) | `kar-dagitimi` ST; `gercek-vergi-yuku` `g-st`; `ortulu-sermaye` `o-r`; `para-cekme` `p-st`; `sahis-limited` `s-st`; `is-kurma-maliyeti` `k-wht`; `yurt-disi-odeme` (kâr payı) | 7 araç | S | Değişirse 7 dosya ayrı ayrı düzeltilmek zorunda (merkezî değer önerisi §5) |
| P-20 | Kurumlar vergisi %25 (finans %30); yurt içi asgari KV %10; ihracat 5 puan; üretim 1 puan (2026); sanayi sicil üretim kazancı %12,5 (2027'den, 7582 sayılı Kanun) | KVK md. 32, 32/C | `kurumlar-vergisi`; `gercek-vergi-yuku`; `hizmet-ihracati`; `basa-bas` `b-kv`; `finansman-gider` `f-k`; `ortulu-sermaye` `o-v`; `para-cekme` `p-kv`; `sahis-limited` `s-kv`; `proje-karliligi`; `yatirim-geri-donus` `y-kv`; `leasing-kredi` `l-kv`; `binek-arac` `b-v`; `arac-al-kirala`; `is-kurma-maliyeti` (0,25); `yeniden-degerleme` `r-kv` | 15 araç | S | ✅ Teyit 19.12.2026: 7582 sayılı Kanun (RG 04.06.2026/33270) KVK 32/8 — sanayi sicil belgeli ve fiilen üretim yapan kurumların münhasıran üretim kazançları ile zirai üretim kazançlarına %12,5; 2027 ve izleyen dönem kazançlarına (özel hesap döneminde 2027 takvim yılında başlayan dönemden) uygulanır. 1 puan indirimi yeni metinde yok (yerini %12,5 alır); bu kazançlara 32/7 kapsamında ayrıca indirim uygulanmaz. İhracat indiriminin 2027 oranı ayrıca teyit edilmedi. Araçtaki "nitelikli üretim kazancı" ifadesi kanun lafzıyla uyumlu hâle getirilmeli (onay). `kurumlar-vergisi` 2027 dönem seçimi gerektirecek (canlı motor değişmedi). |
| P-21 | Hizmet ihracatı kazanç indirimi %100 (1.1.2026'dan) | KVK md. 10/1-ğ; GVK 89/1-13; CBK 11257 (RG 30.04.2026) | `hizmet-ihracati` `h-o`; `proje-karliligi` | hizmet-ihracati, proje-karliligi | S | 2025 ve öncesi dönem için %80 seçeneği yok (geçmiş yıl notu) |
| P-22 | Finansman gider kısıtlaması %10 | KVK 11/1-i; CBK 3490 | `finansman-gider` `f-r` | finansman-gider | S | — |
| P-23 | KDV oranları %20 / %10 / %1 | KDVK md. 28; CBK 7346 | `kar-marji`, `kira`, `isletme-sermayesi`, `serbest-meslek`, `yurt-disi-odeme`, `binek-arac`, `arac-al-kirala`, `ithalat`, `leasing-kredi`, `nakit-akis`, `tasima`, `kdv-tevkifat` | 12 araç | S | — |
| P-24 | Stopaj: kira %20, serbest meslek %20; yurt dışı ödemeler oran tablosu | GVK md. 94; BKK 2009/14592; KVK md. 30; BKK 2009/14594 | `kira` `k-stp`; `kira-geliri` ST; `serbest-meslek`; `yurt-disi-odeme` (sm, ghak, kira, kar, reklam, vade, kredi, ticari) | kira, kira-geliri, serbest-meslek, yurt-disi-odeme | S | — |
| P-25 | Ücret damga vergisi binde 7,59 | DVK (1) sayılı tablo IV-1 | `huzur-hakki` DV; `issizlik-maasi` DV; `para-cekme` DV; `sahis-limited` DV | 4 araç | S | — |
| P-26 | Maktu damga vergisi tutarları 2026 (beyannameler, bilanço) | DVK; yeniden değerleme | `bulten/_tablolar-2026`; `tek-sayfa` (Damga vergisi 2026) | (araç değil) Pratik bilgiler, bülten | Y | `_tablolar-2027.html` oluşturulmalı; sayfala.py yıl değişkeniyle seçiyor |
| P-27 | SGK istisna tutarları 2026 (çocuk/aile yardımı, yemek, ÖSS/BES) | 5510 md. 80 | `bulten/_tablolar-2026`; `tek-sayfa` | (araç değil) | Y | Asgari ücrete bağlı |
| P-28 | Kredi BSMV/KKDF: tüketici %15/%15; konut 0; ticari BSMV %5, KKDF %0 | 6802 md. 28–33; 88/12944 ve oran kararları; 7491 | `kredi` TUR; `erken-kapama` `e-v`; `leasing-kredi` `l-kb`, `l-kk`; `faktoring` `f-b`, `f-kk`; `cek-senet-iskonto` `c-b`; `arac-al-kirala` `a-b` | 7 araç | S | — |
| P-29 | Tüketici kredisi tahsis ücreti azami binde 5 (+%15 BSMV) | TCMB ücret düzenlemesi | `kredi` | kredi | S | — |
| P-30 | Ticari kredi erken ödeme ücreti azami formülü (01.07.2024'ten) | TCMB 2020/4 Tebliği md. 11 | `erken-kapama` | erken-kapama | S | — |
| P-31 | Tapu harcı binde 20 + binde 20 | Harçlar K. (4) sayılı tarife 20/a | `tapu-harci` `t-o` | tapu-harci | S | Döner sermaye yıllık ama kullanıcı girdisi |
| P-32 | Şirket kuruluşu: Rekabet payı binde 0,4; asgari sermaye A.Ş. 250.000 / Ltd. 50.000; sicil-ilan-noter tahmini 17.000 TL | TTK; Rekabet Kurumu | `is-kurma-maliyeti` (`rek`, `ser`, `k-res`) | is-kurma-maliyeti | Y | 17.000 TL tahmini gider kalemi; sicil/ilan/noter ücretleri yıl başında güncellenir |
| P-33 | ÇVÖA stopaj oranları (09.09.2026 gözden geçirme) | GİB anlaşma listesi; KVK md. 30/9 | `cvoa` YOK ve tablo; `proje-karliligi` U; `yurt-disi-odeme` | cvoa, proje-karliligi, yurt-disi-odeme | S | Yeni anlaşma/protokolde güncellenir; tarih damgası yıl başında yenilenmeli |
| P-34 | Sektör çarpanları (Damodaran, Ocak 2026) | Damodaran (NYU Stern) | `sirketim-ne-kadar` SEK | sirketim-ne-kadar | A | Ocak 2027 verisi yayımlanınca |
| P-35 | Varsayılan yıl ve yıl listeleri: amortisman `a-yil`=2026; çek-senet varsayılan yıl 2026; nakit akış yıl listesi 2026–2028 (2027 seçili); kira geliri alış yılı listesi 2021–2026; KDV tevkifat oran listesi tarihi 14.11.2026; vergi borcu taksit `y=2027` | — | ilgili araçlar | amortisman, cek-senet-iskonto, nakit-akis, kira-geliri, kdv-tevkifat, vergi-borcu-taksit | A | Yıl başında arayüz güncellemesi; kira geliri 5 yıllık %5 indirimi penceresi kayar (2022 düşer, 2027 eklenir) |
| P-36 | Menşe beyanı 6.000 EUR eşiği | Pan-Avrupa-Akdeniz menşe konvansiyonu | `ihracat-belgeleri` | ihracat-belgeleri | S | — |
| P-37 | İşsizlik ödeneği: %40, tavan asgari ücretin %80'i (26.424 TL) | 4447 md. 50 | `issizlik-maasi` TAV | issizlik-maasi | Y | P-03'ten türer |
| P-38 | SEO başlıklarında yıl: 8 aracın sayfa başlığında "2026" (arac-al-kirala, deger-artis, huzur-hakki, issizlik-maasi, kdv-tevkifat, kira-geliri, mevduat, sahis-limited) ve metinde "Parametreler 2026 içindir" notları | — | META `baslik` ve not satırları | 8 araç (+ metinde 2026 geçen 23 araç) | A | Adresler yılsız (iyi); başlık ve not yalnız 2027 değerleri yayımlanınca değişmeli |

## 3. Araç bazında sınıflandırma (54 araç)

**Her yıl değişen değer içeren 20 araç** (2027 geçişinde değer güncellemesi gerekir): amortisman (P-07, P-35), arac-al-kirala (P-07, P-38), binek-arac (P-07), cek-senet-iskonto (P-35), deger-artis (P-01, P-08, P-09, P-15, P-38), gecikme-zammi (P-16), hizmet-ihracati (P-01), huzur-hakki (P-02, P-03, P-04, P-38), is-kurma-maliyeti (P-03, P-06, P-32), issizlik-maasi (P-03, P-04, P-37, P-38), kar-dagitimi (P-01, P-10), kdv-tevkifat (P-14, P-35, P-38), kira-geliri (P-01, P-10–P-13, P-35, P-38), mevduat (P-18, P-38), nakit-akis (P-35), para-cekme (P-01–P-04, P-06, P-10), sahis-limited (P-01–P-03, P-06, P-10, P-38), sirketim-ne-kadar (P-34), vergi-borcu-taksit (P-17, P-35), yeniden-degerleme (P-15). Bu araçların çoğunda P-19…P-25 grubundaki sabit oranlar da bulunur.

**Yalnız kanun/karar ile sabit oran içeren 24 araç** (oran değişmedikçe güncelleme gerekmez; değişirse ilgili P kodundaki bütün dosyalar düzeltilir): basa-bas (P-20), cvoa (P-33), erken-kapama (P-28, P-30), faktoring (P-28), finansman-gider (P-20, P-22), gercek-vergi-yuku (P-19, P-20), ihracat-belgeleri (P-36), isletme-sermayesi (P-23), ithalat (P-23), kar-marji (P-23), kira (P-23, P-24), kredi (P-28, P-29), kur-farki (P-20), **kurumlar-vergisi (P-20; 2027 kazançları için %12,5 sanayi sicil üretim oranı kanunla belli, dönem seçimi gerekecek)**, leasing-kredi (P-20, P-23, P-28), ortulu-sermaye (P-19, P-20), proje-karliligi (P-20, P-21, P-33), reel-faiz (P-20, metinde), serbest-meslek (P-23, P-24), tapu-harci (P-31), tasima (P-23), yatirim-geri-donus (P-20), yillik-izin (İş Kanunu md. 53 süreleri), yurt-disi-odeme (P-19, P-23, P-24, P-33).

**Mevzuat parametresi içermeyen 10 araç** (genel formül, ICC/ISO tanımı veya kullanıcı girdisi): finansal-oran, finansal-saglik, incoterms, kiymet (FOB/CIF), konteyner, kur (kur dönüşümü; TCMB verisi otomatik), packing-list, proje-teklif, sirket-degerleme, zaman-degeri.

Not: `ithalat` (İthalat Maliyeti) bu envanterde yalnız KDV oranı listesiyle yer alır; İthalat 2.0 motoru ayrı projedir (SNS-D003/D007) ve bu çalışmada dokunulmadı.

## 4. 2027 geçişinde güncellenecek yazılar ve sayfalar

| Sayfa | Gerekçe | Ne zaman |
|---|---|---|
| Pratik bilgiler "Oranlar ve tutarlar 2026" (`tek-sayfa`, `bulten/_tablolar-2026.html`) | P-01, P-02, P-03, P-07, P-26, P-27 | 2027 değerleri yayımlanınca `_tablolar-2027.html` eklenir; 2026 tablosu arşivde kalır |
| Bülten Ocak 2027 | Yeni yıl değerleri | Ocak 2027 |
| `yil-sonu-yeniden-degerleme-2026` | P-15 | 2027 oranı ilan edilince yeni yazı (2026 yazısı korunur) |
| `yeniden-degerleme-orani-2026-ve-e-belge-degisiklikleri` | P-15, P-14 | Aynı |
| `madde-18-mi-sirket-mi-2026` | P-01, P-02, P-10 | 2027 tarifesiyle yeni sürüm veya güncelleme notu |
| `gelir-vergisi-beyannamesinde-cozum-yollari` | 2026 beyan sınırı ve amortisman sınırı atıfları | Mart 2027 beyan dönemi öncesi |
| `gecikme-zammi-yuzde-3-2-tecil-faizi-yuzde-29` | P-16 | Oran değişirse |
| `vergi-borclarina-72-ay-taksit-yuzde-18-tecil-faizi` | P-17 | 05.02.2027 sonrası "başvuru süresi doldu" notu |
| `bilgi-fisi-kalkiyor-yazarkasadan-e-arsiv-fatura-2027` | 2027 yürürlük takvimi | Ocak 2027 |
| `emeklilik-prim-gunu-mu-kazanc-mi` | SGK tavanı (P-04) | Asgari ücret ilan edilince |
| `ihracatta-vergisel-avantajlar` + EN/AR/FA `tax-incentives-for-exporters` | P-20 (2027 %12,5 üretim), P-21 | Ocak 2027 |
| EN/AR/FA ana sayfa ve "International" sayfaları | 2026 atıfları | Ocak 2027 gözden geçirme |
| Hesaplama Merkezi kartları (`kaynak/hesap/index.html`) | Başlıklarda 2026 | 2027 değerleri yayımlanınca |

## 5. Geçmiş yıl hesaplarının korunması: mimari öneri (onaya)

Bugünkü durum: değerler araç dosyalarına elle yazılı; aynı değer 4–15 dosyada tekrar ediyor; yıl değişince eski değer siliniyor (istisna: `gecikme-zammi` tarihli listesi ve `deger-artis` yıl anahtarlı IST/TR tabloları). Yıl sonu güncellemesinde bir dosyanın unutulması tutarsız sonuç üretir; geçmiş yılı soran kullanıcı (ör. 2026 kira geliri, Mart 2027 beyanı) yeni yılın değerini görür.

Öneri (aşamalı, her aşama ayrı onay ve test):

1. **Tek parametre deposu:** `kaynak/parametreler/vergi-parametreleri.json`. Her kayıt: `kod` (P-xx), `ad`, `birim`, `gecerlilik_baslangic`, `gecerlilik_bitis`, `deger`, `dayanak` (kanun/karar/tebliğ, RG tarih-sayı), `kaynak_url`, `durum` (`yururlukte` / `ilan_edilmedi`). Bir yılın değeri **silinmez**, yeni satır eklenir. `ilan_edilmedi` kaydının `deger` alanı boş kalır; tahmin girilemez (derleme testi engeller).
2. **Derlemede gömme:** `sayfala.py` depoyu okuyup her sayfaya küçük bir `HM.P` nesnesi olarak gömer (ağ isteği yok; site statik kalır). Araçlar sabit yerine `HM.P.al('P-03', tarih)` ile değeri **işlem tarihine veya hesap yılına göre** alır.
3. **Yıl seçimi:** yıla bağlı araçlarda "Hesap yılı" alanı (öntanımlı: içinde bulunulan yıl; beyan dönemi araçlarında önceki yıl). Değeri `ilan_edilmedi` olan yıl seçilirse araç hesap yapmaz, "Bu yılın tutarı henüz ilan edilmedi" der.
4. **Testler:** (a) her araçtaki her `HM.P.al` kodu depoda var; (b) her yıl için ilan edilmiş değerlerle örnek hesaplar (bugünkü `hesap_testleri.js` 54 araç dökümü) birebir; (c) depoda tahmini değer yok; (d) Pratik bilgiler tablosu ve araçlar aynı değeri gösteriyor.
5. **Yazılar:** yıl adlı yazılar (ör. "…-2026") korunur; yeni yıl için yeni yazı açılır ve eskisine "2027 değerleri için bkz." bağlantısı eklenir. Yılsız yazılarda değerler "2026 için" diye tarihlenir.
6. **Geçiş sırası önerisi:** önce P-01/P-02/P-03/P-04/P-07/P-10 (en çok tekrar eden ve her yıl değişen) → 9 araç; sonra kalanlar. İlk aşama, 2027 değerleri yayımlanmadan **2026 değerleriyle** yapılıp çıktıların bugünküyle birebir aynı olduğu doğrulanır; 2027 değerleri ilan edildikçe yalnız depoya satır eklenir.

Bu öneri İthalat 2.0 motorunu ve `HM.sayi` fonksiyonunu kapsamaz.

## 6. Takip

- SNS-D011 ana takip maddesi açıldı (PROJE-DURUMU). Sonraki adımlar: (1) `deger-artis` 2027 tahmininin kaldırılması — onay; (2) mimari öneri — onay; (3) 2027 değerleri ilan edildikçe P kodlarına göre güncelleme.
- İzlenecek resmî duyurular (Aralık 2026 – Ocak 2027): yıllık GVK genel tebliği (tarife, istisna ve sınırlar), binek otomobil tebliği, asgari ücret kararı, VUK yeniden değerleme ve fatura sınırı tebliğleri, maktu damga vergisi ve harç tutarları, SGK tavan/taban duyurusu.
