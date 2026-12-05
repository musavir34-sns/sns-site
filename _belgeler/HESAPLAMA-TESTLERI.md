# Hesaplama araçları: örnek girdi ve sonuç dökümü

> `araclar/hesap_testleri.js` ile üretildi (2026-12-05). Her araçta sayfadaki **Örnek veriyle doldur** düğmesi çalıştırılmış, ekrandaki girdiler ve sonuçlar olduğu gibi yazılmıştır.
> Bağımsız denetimde: aynı girdilerle beklenen sonucu elle/mevzuattan hesaplayıp bu sonuçlarla karşılaştırın. Farkları araç adresi, girdi ve beklenen değerle bildirin.
> Kullanılan TCMB kurları: 04.12.2026 · USD 50.8084 · EUR 54.8849

## Özet

| Araç | Başlık | Durum |
| --- | --- | --- |
| `amortisman` | Amortisman hesaplama | çalıştı |
| `arac-al-kirala` | Şirkete araç almak mı, kiralamak mı? | çalıştı |
| `basa-bas-noktasi` | Başa baş noktası (break-even) | çalıştı |
| `binek-arac-gider-kisitlamasi` | Binek araç gider kısıtlaması | çalıştı |
| `bugunku-gelecekteki-deger` | Bugünkü ve gelecekteki değer | çalıştı |
| `cek-senet-iskonto` | Çek ve senet iskontosu, yıl sonu reeskont | çalıştı |
| `cifte-vergilendirme-anlasmalari` | Çifte vergilendirme anlaşmaları: ülke bazlı rehber | örnek veri yok |
| `deger-artis-kazanci` | Gayrimenkul değer artış kazancı | çalıştı |
| `faktoring-maliyeti` | Faktoring maliyeti | çalıştı |
| `finansal-oran-analizi` | Finansal oran analizi | çalıştı |
| `finansal-saglik-testi` | Şirket finansal sağlık testi | çalıştı |
| `finansman-gider-kisitlamasi` | Finansman gider kısıtlaması | çalıştı |
| `fob-cif` | FOB · CFR · CIF kıymet | çalıştı |
| `gecikme-zammi-faizi` | Gecikme zammı, gecikme faizi ve pişmanlık zammı | çalıştı |
| `gercek-vergi-yuku` | Şirketimin gerçek vergi yükü | çalıştı |
| `hizmet-ihracati-kazanc-indirimi` | Hizmet ihracatı kazanç indirimi | çalıştı |
| `huzur-hakki` | Huzur hakkı hesaplama | çalıştı |
| `ihracat-belgeleri` | Commercial Invoice, Proforma ve Packing List | çalıştı |
| `incoterms` | Incoterms® 2020 rehberi | örnek veri yok |
| `isletme-sermayesi-ihtiyaci` | İşletme sermayesi ihtiyacı | çalıştı |
| `issizlik-maasi` | İşsizlik maaşı | çalıştı |
| `ithalat-maliyeti` | İthalat maliyet tahmini | çalıştı |
| `kar-dagitimi` | Kâr dağıtımı ve temettü vergisi | çalıştı |
| `kar-marji` | Kâr marjı ve kâr oranı | çalıştı |
| `kdv-tevkifati` | KDV tevkifatı | çalıştı |
| `kira-geliri-vergisi` | Kira geliri vergisi: götürü mü, gerçek gider mi? | çalıştı |
| `kira-stopaj` | Kira stopajı ve brüt–net kira | çalıştı |
| `konteyner` | CBM ve konteyner doluluğu | çalıştı |
| `kredi-erken-kapama` | Kredi erken kapama | çalıştı |
| `kredi-hesaplama` | Kredi hesaplama | çalıştı |
| `kur-donusumu` | Kur dönüşümü | örnek veri yok |
| `kur-farki-hesaplama` | Kur farkı hesaplama | çalıştı |
| `kurumlar-vergisi` | Kurumlar vergisi hesaplama | çalıştı |
| `leasing-kredi-karsilastirma` | Leasing mi kredi mi? | çalıştı |
| `mevduat-net-getiri` | Mevduat net getirisi | çalıştı |
| `nakit-akis-projeksiyonu` | 12 aylık nakit akış projeksiyonu | çalıştı |
| `ortulu-sermaye` | Örtülü sermaye hesaplama | çalıştı |
| `packing-list` | Packing list ve taşıma ağırlığı | çalıştı |
| `reel-faiz` | Reel faiz | çalıştı |
| `sahis-limited-karsilastirma` | Şahıs şirketi mi, limited şirket mi? | çalıştı |
| `serbest-meslek-makbuzu` | Serbest meslek makbuzu hesaplama | çalıştı |
| `sirket-degerleme` | Şirket değerleme | çalıştı |
| `sirketim-ne-kadar-eder` | Şirketim ne kadar eder? | çalıştı |
| `sirketten-para-cekme` | Şirketimden nasıl para çekmeliyim? | çalıştı |
| `tapu-harci` | Tapu harcı hesaplama | çalıştı |
| `tasima-karsilastirma` | Taşıma şekli karşılaştırma | çalıştı |
| `turkiyede-is-kurma-maliyeti` | Cost of setting up a company in Türkiye | çalıştı |
| `uluslararasi-proje-karliligi` | Uluslararası proje kârlılığı | çalıştı |
| `vergi-borcu-taksitlendirme` | Vergi borcu taksitlendirme | çalıştı |
| `yatirim-geri-donus-suresi` | Yatırım geri dönüş süresi, NBD ve İVO | çalıştı |
| `yeniden-degerleme` | Yeniden değerleme (VUK mük. 298/Ç) | çalıştı |
| `yillik-izin` | Yıllık izin hakkı | çalıştı |
| `yurt-disi-odeme-stopaj` | Yurt dışı ödemelerde stopaj ve gross-up | çalıştı |
| `yurt-disi-proje-teklifi` | Yurt dışı proje teklif maliyeti | çalıştı |

---

## Amortisman hesaplama

`/hesaplama-merkezi/amortisman/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Varlık türü | Binek otomobil |
| Maliyet bedeli (TL) | 2.000.000 |
| Faydalı ömür (yıl) | 5 |
| Yöntem | Normal (eşit tutarlı) |
| Aktife giriş yılı | 2026 |
| Aktife giriş ayı (kıst amortisman) | Temmuz |
| ÖTV ve KDV | Gider yazılıyor (maliyete eklenmiyor) |
| Amortisman sınırı (TL) | 1.380.000 |
| ÖTV + KDV tutarı (TL) | 1.500.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| İlk yıl amortismanı | 200.000,00 TL | kıst: 6/12 ay |
| Amortisman oranı | %20,00 | normal, 5 yıl |
| Gider yazılabilecek toplam | 1.380.000,00 TL | sınır 1.380.000 TL üzerinden |
| Kanunen kabul edilmeyen gider | 620.000,00 TL | sınırı aşan 620.000 TL |

**Yıllara göre amortisman**

| Yıl | Amortisman | Gider yazılabilir | KKEG | Birikmiş amortisman | Net değer |
| --- | --- | --- | --- | --- | --- |
| 2026 | 200.000,00 | 138.000,00 | 62.000,00 | 200.000,00 | 1.800.000,00 |
| 2027 | 400.000,00 | 276.000,00 | 124.000,00 | 600.000,00 | 1.400.000,00 |
| 2028 | 400.000,00 | 276.000,00 | 124.000,00 | 1.000.000,00 | 1.000.000,00 |
| 2029 | 400.000,00 | 276.000,00 | 124.000,00 | 1.400.000,00 | 600.000,00 |
| 2030 | 400.000,00 | 276.000,00 | 124.000,00 | 1.800.000,00 | 200.000,00 |
| 2031 | 200.000,00 | 138.000,00 | 62.000,00 | 2.000.000,00 | 0,00 |

**Binek otomobil sınırları**

| Binek otomobil sınırı | 2026 | 2025 |
| --- | --- | --- |
| Amortisman sınırı, ÖTV ve KDV gider yazılıyorsa (ÖTV/KDV hariç) | 1.380.000 TL | 1.100.000 TL |
| Gider yazılabilecek ÖTV + KDV üst sınırı | 1.200.000 TL | 990.000 TL |
| Amortisman sınırı, ÖTV ve KDV maliyete ekleniyorsa | 2.600.000 TL | 2.100.000 TL |
| Kiralanan binek otomobilde aylık kira gideri sınırı | 46.000 TL | 37.000 TL |

---

## Şirkete araç almak mı, kiralamak mı?

`/hesaplama-merkezi/arac-al-kirala/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Anahtar teslim fiyat, ÖTV ve KDV dahil (TL) | 2.400.000 |
| ÖTV oranı (%) | 80 |
| Kullanım süresi (yıl, 1–5) | 3 |
| Süre sonunda tahmini satış bedeli, KDV hariç (TL) | 1.600.000 |
| ÖTV ve KDV'nin muhasebeleştirilmesi | Otomatik (avantajlı olan) |
| Yıllık sahiplik giderleri: kasko, trafik sigortası, MTV, bakım (TL) | 120.000 |
| Kredi tutarı (TL) | 1.200.000 |
| Aylık faiz oranı (%) | 3,00 |
| Vade (ay) | 24 |
| BSMV (faiz üzerinden %) | 5 |
| Aylık kira, KDV hariç (TL) | 75.000 |
| Kiranın yıllık artışı (%) | 25 |
| Vergi oranı (%) | 25 |
| İskonto oranı, yıllık (%) | 30 |
| Fiyat ve sınırların yıllık artışı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Peşin alım | 1.691.349 TL | nominal net 999.660 TL · ÖTV/KDV gider |
| Kredili alım | 1.609.941 TL | nominal net 1.423.144 TL · ÖTV/KDV gider |
| Kiralama | 1.846.213 TL | nominal net 3.170.475 TL |
| En düşük maliyet | Kredili alım | ikinci sıradakinden 81.409 TL daha ucuz (bugünkü değerle) |

**Seçeneklere göre yıllık net nakit çıkışı**

| Dönem | Peşin alım | Kredili alım | Kiralama |
| --- | --- | --- | --- |
| Başlangıç | 2.400.000 | 1.200.000 | 0 |
| 1. yıl | (256.556) | 594.081 | 831.600 |
| 2. yıl | 68.194 | 891.933 | 1.039.500 |
| 3. yıl (satış dahil) | (1.211.979) | (1.262.870) | 1.299.375 |
| Nominal toplam | 999.660 | 1.423.144 | 3.170.475 |
| Bugünkü değer | 1.691.349 | 1.609.941 | 1.846.213 |

**Seçeneklere göre gider, kanunen kabul edilmeyen gider ve KDV**

| Kalem | Peşin alım | Kredili alım | Kiralama |
| --- | --- | --- | --- |
| Gider yazılan toplam | 2.186.917 | 2.455.841 | 2.104.500 |
| Kanunen kabul edilmeyen gider | 226.139 | 335.592 | 1.592.100 |
| Bunun ÖTV ve KDV kısmı | 88.889 | 88.889 | – |
| Amortismanın gider yazılabilen oranı | %100,0 | %92,9 | – |
| Kredi faizi ve BSMV | – | 528.161 | – |
| İndirilen KDV | 0 | 0 | 420.900 |
| Süre sonu net defter değeri | 444.444 | 594.229 | – |

---

## Başa baş noktası (break-even)

`/hesaplama-merkezi/basa-bas-noktasi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Birim satış fiyatı, KDV hariç (TL) | 1.250 |
| Birim değişken maliyet (TL) | 700 |
| Aylık sabit giderler (TL) | 385.000 |
| Hedef aylık kâr, vergi öncesi (TL) | 100.000 |
| Planlanan aylık satış (adet) | 900 |
| Kurumlar vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Başa baş satış adedi (aylık) | 700 adet | birim katkı payı 550,00 TL · katkı payı oranı %44,0 |
| Başa baş cirosu (aylık) | 875.000 TL | yıllık 10.500.000 TL |
| Hedef kâr için satış | 882 adet | ciro 1.102.500 TL · vergi sonrası kâr 75.000 TL |
| Güvenlik marjı | %22,2 | satış %22,2 düşerse başa baş · aylık kâr 110.000 TL · faaliyet kaldıracı 4,50 |

**Satış adedine göre kâr ve zarar**

| Satış (adet) | Ciro | Değişken gider | Sabit gider | Vergi öncesi kâr | Vergi sonrası kâr |
| --- | --- | --- | --- | --- | --- |
| 450 | 562.500 | 315.000 | 385.000 | -137.500 | -137.500 |
| 675 | 843.750 | 472.500 | 385.000 | -13.750 | -13.750 |
| 700 (başa baş) | 875.000 | 490.000 | 385.000 | 0 | 0 |
| 900 (planlanan) | 1.125.000 | 630.000 | 385.000 | 110.000 | 82.500 |
| 1.125 | 1.406.250 | 787.500 | 385.000 | 233.750 | 175.313 |
| 1.350 | 1.687.500 | 945.000 | 385.000 | 357.500 | 268.125 |
| 1.800 | 2.250.000 | 1.260.000 | 385.000 | 605.000 | 453.750 |

---

## Binek araç gider kısıtlaması

`/hesaplama-merkezi/binek-arac-gider-kisitlamasi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Edinme şekli | Satın alındı (2026'da) |
| Araç bedeli, ÖTV ve KDV hariç (TL) | 2.000.000 |
| ÖTV tutarı (TL) | 1.600.000 |
| KDV tutarı (TL) | 720.000 |
| ÖTV ve KDV | İlk yıl gider yazılır |
| Edinme ayı | Ocak |
| Yıllık işletme giderleri: yakıt, bakım, sigorta, otopark vb., KDV hariç (TL) | 300.000 |
| Vergi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Kanunen kabul edilmeyen gider | 1.334.000,00 | matraha eklenecek tutar |
| Gider yazılabilen | 1.686.000,00 | toplam 3.020.000,00 içinden |
| Vergi etkisi | 333.500,00 | KKEG nedeniyle %25 oranla ek vergi |
| Kısıtlama oranı | %44,2 | giderlerin indirilemeyen payı |

**Binek araç giderleri ve kısıtlama**

| Kalem | Toplam | Gider yazılan | KKEG |
| --- | --- | --- | --- |
| ÖTV + KDV (ilk yıl) | 2.320.000,00 | 1.200.000,00 | 1.120.000,00 |
| Amortisman (ilk yıl) | 400.000,00 | 276.000,00 | 124.000,00 |
| İşletme giderleri | 300.000,00 | 210.000,00 | 90.000,00 |
| Toplam | 3.020.000,00 | 1.686.000,00 | 1.334.000,00 |

**Yıllara göre amortisman**

| Yıl | Amortisman | Gider yazılan | KKEG |
| --- | --- | --- | --- |
| 2026 | 400.000,00 | 276.000,00 | 124.000,00 |
| 2027 | 400.000,00 | 276.000,00 | 124.000,00 |
| 2028 | 400.000,00 | 276.000,00 | 124.000,00 |
| 2029 | 400.000,00 | 276.000,00 | 124.000,00 |
| 2030 | 400.000,00 | 276.000,00 | 124.000,00 |
| Toplam | 2.000.000,00 | 1.380.000,00 | 620.000,00 |

---

## Bugünkü ve gelecekteki değer

`/hesaplama-merkezi/bugunku-gelecekteki-deger/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hesap | Düzenli ödemelerin gelecekteki değeri (birikim) |
| Her dönemki ödeme (TL) | 50.000 |
| Yıllık faiz / getiri oranı (%) | 35 |
| Süre (yıl) | 3 |
| Bileşik dönem / ödeme sıklığı | Aylık |
| Ödeme zamanı | Dönem sonunda |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Birikimin gelecekteki değeri | 3.111.508,76 TL | 36 ödeme × 50.000 TL |
| Efektif yıllık oran | %41,20 | nominal yıllık %35,00 |
| Toplam faiz / iskonto | 1.311.508,76 TL | kazanılan faiz |
| Dönem sayısı ve dönem oranı | 36 dönem | dönem oranı %2,917 |

**Yıllara göre değer**

| Yıl sonu | Değer (TL) | Yatırılan toplam | Birikmiş faiz |
| --- | --- | --- | --- |
| 1 | 706.251 | 600.000 | 106.251 |
| 2 | 1.703.464 | 1.200.000 | 503.464 |
| 3 | 3.111.509 | 1.800.000 | 1.311.509 |

---

## Çek ve senet iskontosu, yıl sonu reeskont

`/hesaplama-merkezi/cek-senet-iskonto/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hesap türü | Yıl sonu reeskont (iç iskonto, VUK 281/285) |
| Değerleme / kırdırma tarihi | 2026-12-31 |
| TCMB avans faiz oranı (%) — senette faiz yoksa | 39,75 |
| Reeskontun yönü | Alacak senetleri (gider: 657) |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Toplam reeskont gideri | 82.580,17 TL | 657 Reeskont Faiz Giderleri / 122 Alacak Senetleri Reeskontu |
| Değerlenmiş toplam | 1.067.419,83 TL | bilançoya yansıyan değer |
| Toplam nominal | 1.150.000,00 TL | 4 senet |
| Ağırlıklı ortalama vade | 72 gün | tutara göre ağırlıklı |

**Senet listesi**

| # | Vade tarihi | Tutar (TL) | Senetteki faiz % (yoksa boş) | Gün | Reeskont | Değerlenmiş tutar |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2027-01-31 | 250.000 |  | 31 | 8.274,08 | 241.725,92 |
| 2 | 2027-02-28 | 400.000 |  | 59 | 24.464,57 | 375.535,43 |
| 3 | 2027-03-15 | 180.000 | 36 | 74 | 12.402,23 | 167.597,77 |
| 4 | 2027-04-30 | 320.000 |  | 120 | 37.439,29 | 282.560,71 |

---

## Gayrimenkul değer artış kazancı

`/hesaplama-merkezi/deger-artis-kazanci/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Edinme şekli | Satın alma (bedelli) |
| Alış tarihi (tapu) | 2024-03-10 |
| Satış tarihi (tapu) | 2026-11-20 |
| Alış bedeli (TL) | 3.000.000,00 |
| Alışta ödediğiniz tapu harcı ve giderler (TL) | 120.000,00 |
| Satış bedeli (TL) | 7.500.000,00 |
| Satışta üstlendiğiniz tapu harcı, komisyon vb. (TL) | 150.000,00 |
| Alıştan önceki ayın Yİ-ÜFE endeksi | 3.149,03 |
| Satıştan önceki ayın Yİ-ÜFE endeksi | 5.998,51 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Vergilendirme durumu | Beyan gerekir | beş yıl dolmadan satıldı (süre 10.03.2029 tarihinde doluyor) · beyan Mart 2027 |
| Endekslenmiş maliyet | 5.943.211,47 TL | Yİ-ÜFE artışı %90,49 · endekslendi |
| Değer artış kazancı | 1.406.788,53 TL | istisna 150.000,00 · matrah 1.256.788,53 |
| Gelir vergisi | 322.375,99 TL | 2026 tarifesiyle · vergi ÷ satış bedeli %4,30 |

**Değer artış kazancı hesap tablosu**

| Alış tarihi / satış tarihi | 10.03.2024 / 20.11.2026 |
| --- | --- |
| Alış bedeli + alış giderleri | 3.120.000,00 |
| Alıştan önceki ay Yİ-ÜFE (Şubat 2024) | 3.149,03 |
| Satıştan önceki ay Yİ-ÜFE (Ekim 2026) | 5.998,51 |
| Endeks artışı | %90,49 (≥ %10, endekslenir) |
| Endekslenmiş maliyet | 5.943.211,47 |
| Satış bedeli | 7.500.000,00 |
| Satışta üstlenilen giderler | 150.000,00 |
| Değer artış kazancı | 1.406.788,53 |
| İstisna (2026) | 150.000,00 |
| Vergi matrahı | 1.256.788,53 |
| Gelir vergisi | 322.375,99 |

---

## Faktoring maliyeti

`/hesaplama-merkezi/faktoring-maliyeti/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Fatura / alacak tutarı, KDV dahil (TL) | 1.000.000 |
| Vadeye kalan gün | 90 |
| Ön ödeme oranı (%) | 90 |
| Yıllık iskonto faizi (%) | 42 |
| Faktoring komisyonu (fatura tutarının %'si) | 0,30 |
| BSMV (faiz ve komisyon üzerinden %) | 5 |
| KKDF (faiz üzerinden %) | 0 |
| Diğer masraflar (TL) | 1.500 |
| Gün esası | 360 gün (genel uygulama) |
| Karşılaştırma: banka kredisi yıllık faizi (%) | 40 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Bugün net ele geçen | 796.125,00 TL | ön ödeme 900.000,00 TL (%90) |
| Toplam faktoring maliyeti | 103.875,00 TL | faturanın %10,39'si · net tutarın %13,05'si |
| Efektif yıllık maliyet | %64,44 | bileşik · basit yıllık %52,92 |
| Vade sonunda kalan tahsilat | 100.000,00 TL | 90 gün sonra, borçlu ödediğinde |

**Faktoring maliyet dökümü**

| Kalem | Tutar (TL) | Faturaya oranı |
| --- | --- | --- |
| Ön ödeme | 900.000,00 | %90,00 |
| İskonto faizi | -94.500,00 | %-9,45 |
| Komisyon | -3.000,00 | %-0,30 |
| BSMV | -4.875,00 | %-0,49 |
| Diğer masraflar | -1.500,00 | %-0,15 |
| Bugün net ele geçen | 796.125,00 | %79,61 |
| Vade sonunda kalan | 100.000,00 | %10,00 |
| Toplam tahsilat | 896.125,00 | %89,61 |

---

## Finansal oran analizi

`/hesaplama-merkezi/finansal-oran-analizi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hazır değerler (10) | 4.200.000 |
| Menkul kıymetler (11) | 0 |
| Ticari alacaklar (12) | 9.800.000 |
| Diğer alacaklar (13) | 600.000 |
| Stoklar (15) | 7.400.000 |
| Diğer dönen varlıklar (17–19) | 1.300.000 |
| Duran varlıklar toplamı (2) | 14.500.000 |
| Kısa vadeli mali borçlar (30) | 6.200.000 |
| Ticari borçlar (32) | 7.100.000 |
| Diğer kısa vadeli yabancı kaynaklar (33–39) | 2.300.000 |
| Uzun vadeli mali borçlar (40) | 5.400.000 |
| Diğer uzun vadeli yabancı kaynaklar (42–49) | 800.000 |
| Özkaynaklar (5) | 16.000.000 |
| Ödenmiş sermaye (50) | 5.000.000 |
| Kanuni yedek akçeler (540) | 400.000 |
| Net satışlar (60 − 61) | 52.000.000 |
| Satışların maliyeti (62) | 39.500.000 |
| Faaliyet giderleri (63) | 6.800.000 |
| Diğer faaliyet gelirleri − giderleri (64 − 65) | -300.000 |
| Finansman giderleri (66) | 2.400.000 |
| Olağan dışı gelirler − giderler (67 − 68) | 0 |
| Vergi karşılığı (691) | 750.000 |
| Dönem amortismanı (giderler içinde) | 1.900.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Cari oran | 1,49 | önceki dönem 1,65 |
| Yabancı kaynak / aktif | %57,7 | önceki dönem %56,8 |
| FAVÖK marjı | %14,6 | FAVÖK 7.600.000 TL · önceki %13,3 |
| Özkaynak kârlılığı | %15,1 | net kâr 2.250.000 TL · ortalama özkaynağa göre |

**Bilanço ve gelir tablosu girişleri** (ilk 14 satır / 31)

| Kalem (TL) | Cari dönem | Önceki dönem |
| --- | --- | --- |
| Dönen varlıklar |  |  |
| Hazır değerler (10) | 4.200.000 | 3.100.000 |
| Menkul kıymetler (11) | 0 | 0 |
| Ticari alacaklar (12) | 9.800.000 | 8.200.000 |
| Diğer alacaklar (13) | 600.000 | 500.000 |
| Stoklar (15) | 7.400.000 | 6.100.000 |
| Diğer dönen varlıklar (17–19) | 1.300.000 | 1.100.000 |
| Dönen varlıklar toplamı | 23.300.000 | 19.000.000 |
| Duran varlıklar toplamı (2) | 14.500.000 | 12.800.000 |
| Aktif toplamı | 37.800.000 | 31.800.000 |
| Kaynaklar |  |  |
| Kısa vadeli mali borçlar (30) | 6.200.000 | 5.100.000 |
| Ticari borçlar (32) | 7.100.000 | 4.550.000 |

**Likidite oranları**

| Oran | Cari | Önceki | Değerlendirme |
| --- | --- | --- | --- |
| Cari orandönen varlıklar ÷ kısa vadeli yabancı kaynaklar | 1,49 | 1,65 | !Dikkatölçü: 1,5 ve üzeri |
| Asit-test oranı(dönen varlıklar − stoklar) ÷ KVYK | 1,02 | 1,12 | ✓İyiölçü: 1 ve üzeri |
| Nakit oranı(hazır değerler + menkul kıymetler) ÷ KVYK | 0,27 | 0,27 | ✓İyiölçü: 0,20 ve üzeri |
| Net işletme sermayesidönen varlıklar − KVYK | 7.700.000 TL | 7.450.000 TL | ✓İyiölçü: pozitif |

**Finansal yapı oranları**

| Oran | Cari | Önceki | Değerlendirme |
| --- | --- | --- | --- |
| Kaldıraç oranıyabancı kaynaklar ÷ aktif toplamı | %57,7 | %56,8 | !Dikkatölçü: %50 ve altı |
| Borç / özkaynakyabancı kaynaklar ÷ özkaynaklar | 1,36 | 1,31 | !Dikkatölçü: 1 ve altı |
| Özkaynak / aktifözkaynaklar ÷ aktif toplamı | %42,3 | %43,2 | ✓İyiölçü: %40 ve üzeri |
| Kısa vadeli borç payıKVYK ÷ yabancı kaynaklar | %71,6 | %64,0 | sektöre göre değişir |
| Faiz karşılama(vergi öncesi kâr + finansman gideri) ÷ finansman gideri | 2,25 | 1,86 | !Dikkatölçü: 3 ve üzeri |
| Net borç / FAVÖK(mali borçlar − hazır değerler − menkul kıymetler) ÷ FAVÖK | 0,97 | 1,37 | ✓İyiölçü: 2 ve altı |

**Faaliyet oranları**

| Oran | Cari | Önceki | Değerlendirme |
| --- | --- | --- | --- |
| Alacak devir hızınet satışlar ÷ ortalama ticari alacaklar | 5,78 | 5,24 | sektöre göre değişir |
| Alacak tahsil süresi365 ÷ alacak devir hızı | 63 gün | 70 gün | sektöre göre değişir |
| Stok devir hızısatışların maliyeti ÷ ortalama stok | 5,85 | 5,41 | sektöre göre değişir |
| Stokta kalma süresi365 ÷ stok devir hızı | 62 gün | 67 gün | sektöre göre değişir |
| Borç ödeme süresiortalama ticari borçlar ÷ satışların maliyeti × 365 | 54 gün | 50 gün | sektöre göre değişir |
| Nakit dönüşüm süresitahsil süresi + stok süresi − borç ödeme süresi | 72 gün | 87 gün | !Dikkatölçü: 60 gün ve altı |
| Aktif devir hızınet satışlar ÷ ortalama aktif | 1,49 | 1,35 | sektöre göre değişir |

**Kârlılık oranları**

| Oran | Cari | Önceki | Değerlendirme |
| --- | --- | --- | --- |
| Brüt kâr marjıbrüt kâr ÷ net satışlar | %24,0 | %23,3 | kârlı |
| FAVÖK marjıFAVÖK ÷ net satışlar | %14,6 | %13,3 | kârlı |
| Faaliyet kâr marjıfaaliyet kârı ÷ net satışlar | %11,0 | %9,5 | kârlı |
| Net kâr marjınet kâr ÷ net satışlar | %4,3 | %3,1 | kârlı |
| Aktif kârlılığınet kâr ÷ ortalama aktif | %6,5 | %4,2 | kârlı |
| Özkaynak kârlılığınet kâr ÷ ortalama özkaynak | %15,1 | %9,8 | kârlı |

---

## Şirket finansal sağlık testi

`/hesaplama-merkezi/finansal-saglik-testi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hazır değerler: kasa, banka (TL) | 4.200.000 |
| Stoklar (TL) | 7.400.000 |
| Dönen varlıklar toplamı (TL) | 23.300.000 |
| Aktif toplamı (TL) | 37.800.000 |
| Kısa vadeli yabancı kaynaklar (TL) | 15.600.000 |
| Uzun vadeli yabancı kaynaklar (TL) | 6.200.000 |
| Banka kredileri ve diğer finansal borçlar (TL) | 11.600.000 |
| Birikmiş kârlar: yedekler + geçmiş yıl kâr/zararı (TL, ±) | 8.500.000 |
| Net satışlar (TL) | 52.000.000 |
| Faaliyet kârı, FVÖK (TL, ±) | 5.700.000 |
| Amortisman (TL) | 1.900.000 |
| Finansman giderleri (TL) | 2.400.000 |
| Dönem net kârı (TL, ±) | 2.250.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Altman Z'' skoru | 3,85 | güvenli bölge |
| Cari oran | 1,49 | asit-test 1,02 |
| Net borç / FAVÖK | 0,97 | net borç 7.400.000 TL · FAVÖK 7.600.000 TL |
| Özkaynak kârlılığı | %14,1 | net kâr ÷ özkaynak |

**Finansal sağlık göstergeleri**

| Başlık | Gösterge | Değer | Durum | Puan |
| --- | --- | --- | --- | --- |
| Likidite | Cari oran | 1,49 | ✓İyi | 12,4 |
| Asit-test oranı | 1,02 | ✓İyi | 12,5 |  |
| Borçluluk | Yabancı kaynak / aktif | %57,7 | ✓İyi | 9,8 |
| Net borç / FAVÖK | 0,97 | ✓İyi | 12,5 |  |
| Kârlılık | FAVÖK marjı | %14,6 | ✓İyi | 12,2 |
| Aktif kârlılığı | %6,0 | !Dikkat | 9,3 |  |
| Finansal risk | Faiz karşılama | 2,38 | !Dikkat | 8,6 |
| Altman Z'' | 3,85 | ✓İyi | 12,5 |  |

---

## Finansman gider kısıtlaması

`/hesaplama-merkezi/finansman-gider-kisitlamasi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yabancı kaynaklar toplamı: kısa + uzun vadeli borçlar (TL) | 20.000.000 |
| Öz kaynaklar (TL, ±) | 8.000.000 |
| Dönemin finansman giderleri: faiz, kur farkı, komisyon vb. (TL) | 4.000.000 |
| Kısıtlama oranı (%) | 10 |
| Kurumlar vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Kanunen kabul edilmeyen gider | 240.000,00 | matraha eklenecek tutar |
| Vergi etkisi | 60.000,00 | %25 vergi oranıyla ek vergi |
| Kısıtlamaya tabi gider | 2.400.000,00 | aşan kısım oranı %60,00 |
| Kısıtlamadan çıkmak için | 12.000.000,00 | öz kaynak artışı; nakit artırımla borç kapatılırsa 6.000.000,00 |

---

## FOB · CFR · CIF kıymet

`/hesaplama-merkezi/fob-cif/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Bilinen kıymet | 100.000 |
| Bu kıymetin teslim şekli | FOB (yükleme limanında, gemi güvertesinde) |
| Para birimi | USD · ABD doları |
| Navlun (aynı para biriminde) | 4.500 |
| Sigorta prim oranı (%) | 0,30 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| FOB | 100.000,00 USD |  |
| Navlun | 4.500,00 USD |  |
| CFR | 104.500,00 USD |  |
| Sigorta primi | 345,99 USD | Teminat (%110): 115.330,59 USD |
| CIF | 104.845,99 USD | ≈ 5.336.650,50 TL (TCMB satış 50,8999, 04.12.2026) |

---

## Gecikme zammı, gecikme faizi ve pişmanlık zammı

`/hesaplama-merkezi/gecikme-zammi-faizi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hesap türü | Gecikme zammı (vadesinde ödenmeyen borç) |
| Borç aslı (TL) | 100.000 |
| Vade tarihi (normal vade) | 2025-09-26 |
| Ödeme tarihi | 2026-12-15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Gecikme zammı | 55.107,85 | borcun %55,11'i |
| Toplam ödenecek | 155.107,85 | asıl 100.000,00 + gecikme zammı |
| Geçen süre | 14 ay 19 gün | 445 gün · 26.09.2025 – 15.12.2026 |
| Ortalama aylık oran | %3,77 | 14,63 ay karşılığı |

**Oran dönemlerine göre döküm**

| Dönem | Süre | Aylık oran | Tutar |
| --- | --- | --- | --- |
| 26.09.2025 – 26.10.2025 | 1 ay | %4,5 | 4.500,00 |
| 26.10.2025 – 26.11.2025 | 1 ay | %4,165 karma | 4.164,52 |
| 26.11.2025 – 26.11.2026 | 12 ay | %3,7 | 44.400,00 |
| 26.11.2026 – 15.12.2026 | 19 gün | %3,226 | 2.043,33 |
| Toplam |  |  | 55.107,85 |

**Gecikme zammı oranları**

| Yürürlük | Aylık oran |
| --- | --- |
| 27.11.2026 | %3,2 |
| 13.11.2025 | %3,7 |
| 21.05.2024 | %4,5 |
| 14.11.2023 | %3,5 |
| 21.07.2022 | %2,5 |
| 30.12.2019 | %1,6 |
| 19.10.2010 | %1,4 |

---

## Şirketimin gerçek vergi yükü

`/hesaplama-merkezi/gercek-vergi-yuku/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Ticari bilanço kârı, vergi öncesi (TL, ±) | 10.000.000 |
| Kanunen kabul edilmeyen giderler (TL) | 800.000 |
| Asgari vergide de düşülen istisnalar: iştirak kazancı vb. (TL) | 500.000 |
| Asgari vergide düşülmeyen istisna ve indirimler: yatırım indirimi, yurt dışı kazanç vb. (TL) | 6.000.000 |
| Mahsup edilecek geçmiş yıl zararları (TL) | 1.000.000 |
| Kurumlar vergisi oranı (%) | 25 |
| Asgari kurumlar vergisi | Uygulanır |
| SGK işveren payı ve işsizlik primi (TL) | 2.400.000 |
| Damga vergisi (TL) | 120.000 |
| Emlak vergisi, MTV, harçlar (TL) | 180.000 |
| BSMV, KKDF ve diğer (TL) | 90.000 |
| Net kârın dağıtılacak kısmı (%) | 50 |
| Kâr payı stopajı (%) | 15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Ödenecek kurumlar vergisi | 930.000,00 TL | asgari vergi devrede: normal hesaba göre +105.000,00 TL |
| Kurumlar vergisinin efektif oranı | %9,3 | yasal oran %25 · istisna/zarar oranı düşürüyor |
| KKEG'nin vergi maliyeti | 200.000,00 TL | 800.000 TL KKEG × %25 |
| Gerçek toplam vergi yükü | %34,4 | 4.400.250 TL devlete · 8.389.750 TL şirkette ve ortakta |

**Kurumlar vergisi ve asgari kurumlar vergisi hesabı**

| Kalem | Kurumlar vergisi | Asgari kurumlar vergisi |
| --- | --- | --- |
| Ticari bilanço kârı | 10.000.000,00 | 10.000.000,00 |
| + Kanunen kabul edilmeyen giderler | 800.000,00 | 800.000,00 |
| − Asgari vergide de düşülen istisnalar | 500.000,00 | 500.000,00 |
| − Diğer istisna ve indirimler | 6.000.000,00 | düşülmez |
| − Geçmiş yıl zararları | 1.000.000,00 | 1.000.000,00 |
| Matrah | 3.300.000,00 | 9.300.000,00 |
| Oran | %25 | %10 |
| Hesaplanan vergi | 825.000,00 | 930.000,00 |
| Ödenecek kurumlar vergisi: 930.000,00 TL (asgari kurumlar vergisi) |  |  |

**Toplam vergi yükü**

| Kurumlar vergisi | 930.000,00 | %7,3 |
| --- | --- | --- |
| SGK işveren payı ve işsizlik primi | 2.400.000,00 | %18,8 |
| Damga vergisi | 120.000,00 | %0,9 |
| Emlak vergisi, MTV, harçlar | 180.000,00 | %1,4 |
| BSMV, KKDF ve diğer | 90.000,00 | %0,7 |
| Kâr payı stopajı (50% dağıtım) | 680.250,00 | %5,3 |
| Devlete giden toplam | 4.400.250,00 | %34,4 |
| Vergiler öncesi kazanç (ticari kâr + diğer vergi ve yükler) | 12.790.000,00 |  |

---

## Hizmet ihracatı kazanç indirimi

`/hesaplama-merkezi/hizmet-ihracati-kazanc-indirimi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Mükellef | Şirket: kurumlar vergisi (KVK 10/1-ğ) |
| Hizmet ihracatı kazancı, giderler düşülmüş (TL) | 6.000.000 |
| Diğer kazançlar, yurt içi faaliyetler (TL) | 1.000.000 |
| İndirim oranı (%) | 100 |
| Bedel beyanname süresine kadar Türkiye'ye getirildi mi? | Evet |
| Kurumlar vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Vergi tasarrufu | 1.050.000,00 | asgari vergi tasarrufu sınırladı |
| İndirimle ödenecek vergi | 700.000,00 | asgari vergi devrede (%10 × 7.000.000,00) |
| İndirim olmasaydı | 1.750.000,00 | %25 × 7.000.000,00 |
| Hizmet ihracatı kazancının efektif vergisi | %7,50 | asgari vergi nedeniyle |

**İndirimli ve indirimsiz karşılaştırma**

| Kalem | İndirimsiz | İndirimli |
| --- | --- | --- |
| Toplam kazanç | 7.000.000,00 | 7.000.000,00 |
| − Hizmet ihracatı indirimi | 0,00 | -6.000.000,00 |
| Matrah | 7.000.000,00 | 1.000.000,00 |
| Hesaplanan kurumlar vergisi | 1.750.000,00 | 250.000,00 |
| Asgari kurumlar vergisi (%10) | 700.000,00 | 700.000,00 |
| Ödenecek | 1.750.000,00 | 700.000,00 |

---

## Huzur hakkı hesaplama

`/hesaplama-merkezi/huzur-hakki/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hesap yönü | Brütten nete |
| Aylık brüt huzur hakkı (TL) | 100.000,00 |
| İlk ödeme ayı | Ocak |
| Asgari ücret istisnası | Uygulanır (başka işverenden ücret yok ya da en yüksek ücret bu) |
| SGK primi | Kesilmez: hizmet akdi yok (ör. ortak yönetim kurulu üyesi, 4/b) |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| İlk ay net | 88.703,02 TL | brüt 100.000,00 · son ay net 78.106,80 TL |
| Yıllık toplam net | 965.281,57 TL | 12 ödeme · toplam brüt 1.200.000,00 TL |
| Toplam gelir vergisi | 228.618,80 TL | hesaplanan 286.500,00 − istisna 57.881,20 TL |
| Toplam damga vergisi ve SGK | 6.099,63 TL | damga vergisi 6.099,63 · toplam kesinti oranı %19,6 |

**Aylara göre huzur hakkı brüt–net hesabı**

| Ay | Brüt | SGK | GV matrahı | Kümülatif matrah | Hesaplanan GV | Asgari ücret istisnası | Kesilen GV | Damga vergisi | Net |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ocak | 100.000,00 | 0,00 | 100.000,00 | 100.000,00 | 15.000,00 | 4.211,33 | 10.788,68 | 508,30 | 88.703,02 |
| Şubat | 100.000,00 | 0,00 | 100.000,00 | 200.000,00 | 15.500,00 | 4.211,33 | 11.288,68 | 508,30 | 88.203,02 |
| Mart | 100.000,00 | 0,00 | 100.000,00 | 300.000,00 | 20.000,00 | 4.211,33 | 15.788,68 | 508,30 | 83.703,02 |
| Nisan | 100.000,00 | 0,00 | 100.000,00 | 400.000,00 | 20.000,00 | 4.211,32 | 15.788,68 | 508,30 | 83.703,02 |
| Mayıs | 100.000,00 | 0,00 | 100.000,00 | 500.000,00 | 27.000,00 | 4.211,33 | 22.788,68 | 508,30 | 76.703,02 |
| Haziran | 100.000,00 | 0,00 | 100.000,00 | 600.000,00 | 27.000,00 | 4.211,33 | 22.788,68 | 508,30 | 76.703,02 |
| Temmuz | 100.000,00 | 0,00 | 100.000,00 | 700.000,00 | 27.000,00 | 4.537,75 | 22.462,25 | 508,30 | 77.029,45 |
| Ağustos | 100.000,00 | 0,00 | 100.000,00 | 800.000,00 | 27.000,00 | 5.615,10 | 21.384,90 | 508,30 | 78.106,80 |
| Eylül | 100.000,00 | 0,00 | 100.000,00 | 900.000,00 | 27.000,00 | 5.615,10 | 21.384,90 | 508,30 | 78.106,80 |
| Ekim | 100.000,00 | 0,00 | 100.000,00 | 1.000.000,00 | 27.000,00 | 5.615,10 | 21.384,90 | 508,30 | 78.106,80 |
| Kasım | 100.000,00 | 0,00 | 100.000,00 | 1.100.000,00 | 27.000,00 | 5.615,10 | 21.384,90 | 508,30 | 78.106,80 |
| Aralık | 100.000,00 | 0,00 | 100.000,00 | 1.200.000,00 | 27.000,00 | 5.615,10 | 21.384,90 | 508,30 | 78.106,80 |
| Toplam | 1.200.000,00 | 0,00 | 1.200.000,00 |  | 286.500,00 | 57.881,20 | 228.618,80 | 6.099,63 | 965.281,57 |

---

## Commercial Invoice, Proforma ve Packing List

`/hesaplama-merkezi/ihracat-belgeleri/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Firma unvanı | Örnek Endüstri Ürünleri Tic. A.Ş. |
| Telefon | +90 212 000 00 00 |
| Vergi dairesi ve no | Örnek Tax Office · Tax ID 000 000 0000 |
| Web / e-posta | www.ornek.com.tr |
| Adres | Örnek Mah. Sanayi Cad. No: 10 34000 İstanbul, Türkiye |
| Kurumsal renk | #1f4e79 |
| Alıcı unvanı | Sample Trading Co. |
| İletişim (telefon, e-posta) | +974 0000 0000 · info@sample.qa |
| Adres | Industrial Zone, Street 5 Doha / Qatar |
| Belge türü | Commercial Invoice (ticari fatura) |
| Fatura no | EXP-2026-001 |
| Fatura tarihi | 2026-12-05 |
| Para birimi | USD |
| Teslim şekli (Incoterms 2020) · hangisi? ↗ | CIF |
| Teslim yeri | Hamad Port |
| Menşe ülke | Türkiye |
| Yükleme limanı / yeri | Ambarlı, İstanbul |
| Varış limanı / yeri | Hamad Port, Doha |
| Taşıma şekli | Sea |
| Konteyner / araç bilgisi | 1 × 40′ HC |
| Ödeme şekli | T/T 30% advance, 70% against B/L copy |
| Belge konusu (başlığın altında görünür) | Steel Structures & Fasteners — Export Shipment to Qatar |
| Navlun (CFR/CIF vb. için, isteğe bağlı) | 2.450 |
| Sigorta (isteğe bağlı) | 210 |
| Ölçü birimi | cm |
| Kap türü | packages |
| Lehtar (beneficiary) | Örnek Endüstri Ürünleri Tic. A.Ş. |
| Banka ve şube | Sample Bank / Istanbul Branch |
| Hesap | USD / 000-0000000 |
| IBAN | TR00 0000 0000 0000 0000 0000 00 |
| SWIFT | XXXXTRISXXX |
| Banka adresi | Istanbul / Türkiye |
| Beyan / not (faturanın altında görünür) | We hereby certify that this invoice shows the actual price of the goods described, that all particulars are true and correct, and that the origin of the goods is as stated. |
| Menşe beyanı (origin declaration) | Ekleme |
| Kümülasyon ifadesi | Kullanılmıyor |

### Sonuçlar


**Fatura kalemleri**

| # | Tanım (description) | GTİP (HS code) | Miktar | Birim | Birim fiyat | Tutar |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Steel Construction Frame | 7308.90.98.00.18 | 12 | PCS | 4.200 | 50,400.00 | × |
| 2 | Construction Legs | 7308.90.98.00.18 | 48 | PCS | 150 | 7,200.00 | × |
| 3 | M20×50 Bolt | 7318.15.95.00.12 | 300 | PCS | 1,20 | 360.00 | × |
| 4 | Epoxy Adhesive | 3506.10.00.90.19 | 150 | PCS | 6,50 | 975.00 | × |

**Koli ve paket bilgileri**

| # | Konteyner / araç no | Tanım | Kap adedi | Miktar | Birim | Brüt kg | Net kg | Boy | En | Yük. | GTİP |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | XXXU 0000001 | Steel Construction Frame | 12 | 12 | PCS | 5.400 | 5.300 | 300 | 80 | 60 | 7308.90.98.00.18 | × |
| 2 | XXXU 0000001 | Construction Legs | 4 | 48 | PCS | 1.300 | 1.250 | 200 | 60 | 40 | 7308.90.98.00.18 | × |
| 3 | XXXU 0000001 | Fasteners & Adhesive (mixed pallet) | 1 | 450 | PCS | 390 | 365 | 150 | 150 | 150 | 7318.15.95.00.12 | × |

**Tablo**

| # | Description | HS Code | Qty | Unit | Unit Value (USD) | Total Value (USD) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Steel Construction Frame | 7308.90.98.00.18 | 12 | PCS | 4,200.00 | 50,400.00 |
| 2 | Construction Legs | 7308.90.98.00.18 | 48 | PCS | 150.00 | 7,200.00 |
| 3 | M20×50 Bolt | 7318.15.95.00.12 | 300 | PCS | 1.20 | 360.00 |
| 4 | Epoxy Adhesive | 3506.10.00.90.19 | 150 | PCS | 6.50 | 975.00 |
| Subtotal | 58,935.00 |  |  |  |  |  |
| Freight | 2,450.00 |  |  |  |  |  |
| Insurance | 210.00 |  |  |  |  |  |

**Tablo**

| # | Container No. | Description | Pkgs | Qty | G.W. kg | N.W. kg | Dimensions (cm) | m³ | HS Code |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | XXXU 0000001 | Steel Construction Frame | 12 | 12 PCS | 5,400 | 5,300 | 300 × 80 × 60 | 17.280 | 7308.90.98.00.18 |
| 2 | XXXU 0000001 | Construction Legs | 4 | 48 PCS | 1,300 | 1,250 | 200 × 60 × 40 | 1.920 | 7308.90.98.00.18 |
| 3 | XXXU 0000001 | Fasteners & Adhesive (mixed pallet) | 1 | 450 PCS | 390 | 365 | 150 × 150 × 150 | 3.375 | 7318.15.95.00.12 |
| Total | 17 |  | 7,090 | 6,915 |  | 22.575 |  |  |  |

---

## İşletme sermayesi ihtiyacı

`/hesaplama-merkezi/isletme-sermayesi-ihtiyaci/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yıllık net satış, KDV hariç (TL) | 60.000.000 |
| Yıllık satılan malın maliyeti (TL) | 42.000.000 |
| Ortalama alacak tahsil süresi (gün) | 75 |
| Ortalama stokta kalma süresi (gün) | 60 |
| Ortalama borç ödeme süresi (gün) | 45 |
| Alacak ve borçlara eklenecek KDV (%) | 20 |
| Gelecek yıl satış artışı (%) | 30 |
| Finansman maliyeti, yıllık (%) | 40 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Net işletme sermayesi ihtiyacı | 15.484.932 TL | satışın %25,8'i · 3,1 aylık satış kadar |
| Nakit dönüşüm süresi | 90 gün | nakit ortalama bu kadar gün işin içinde bağlı |
| Büyümenin ek nakit ihtiyacı | 4.645.479 TL | satış %30 artarsa, süreler aynı kalırsa |
| Yıllık finansman maliyeti | 6.193.973 TL | %40,0 faizle, ihtiyaç krediyle karşılanırsa |

**İşletme sermayesi kalemleri ve 10 günlük iyileşmenin etkisi**

| Kalem | Gün | Bağlanan tutar (TL) | 10 gün iyileşme etkisi (TL) |
| --- | --- | --- | --- |
| Ticari alacaklar (KDV dahil) | 75 | 14.794.521 | 1.972.603 nakit serbest kalır · yıllık 789.041 TL faiz |
| Stoklar | 60 | 6.904.110 | 1.150.685 nakit serbest kalır · yıllık 460.274 TL faiz |
| Ticari borçlar (KDV dahil) | 45 | -6.213.699 | 1.380.822 nakit serbest kalır · yıllık 552.329 TL faiz |
| Net işletme sermayesi | 90 | 15.484.932 |  |

---

## İşsizlik maaşı

`/hesaplama-merkezi/issizlik-maasi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| İşten ayrılma nedeni | İşveren feshi (haklı neden bildirilmeden ya da geçerli nedenle) |
| Son 3 yılda işsizlik sigortası prim günü | 1080 |
| Ayrılmadan önceki son 120 gün kesintisiz çalıştınız mı? | Evet |
| 1. ay (TL) | 55.000 |
| 2. ay (TL) | 55.000 |
| 3. ay (TL) | 62.000 |
| 4. ay (TL) | 55.000 |
| İşten ayrılış tarihi | 2026-11-20 |
| İŞKUR başvuru tarihi | 2026-12-04 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Hak kazanma | Hak kazanılıyor |  |
| Ödenek süresi | 300 gün | 10 ay |
| Aylık net ödenek | 22.527,71 TL | brüt 22.700,00 · damga vergisi 172,29 |
| Toplam net ödeme | 225.277,07 TL | 300 gün · son 4 ay ortalama brüt 56.750,00 |

**İşsizlik ödeneği şartları**

| Şart | Durum |
| --- | --- |
| Kendi istek ve kusuru dışında işsiz kalma | ✓ Sağlanıyor · İşveren feshi (haklı neden bildirilmeden ya da geçerli nedenle) |
| Son 120 gün kesintisiz hizmet akdi | ✓ Sağlanıyor |
| Son 3 yılda en az 600 gün prim | ✓ Sağlanıyor · 1.080 gün |
| 30 gün içinde İŞKUR başvurusu | ✓ Sağlanıyor · 14. günde başvuru |

**Aylara göre işsizlik ödeneği**

| Ödeme | Gün | Brüt | Damga vergisi | Net |
| --- | --- | --- | --- | --- |
| 1. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 2. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 3. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 4. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 5. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 6. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 7. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 8. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 9. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| 10. ay | 30 | 22.700,00 | 172,29 | 22.527,71 |
| Toplam | 300 | 227.000,00 | 1.722,93 | 225.277,07 |

---

## İthalat maliyet tahmini

`/hesaplama-merkezi/ithalat-maliyeti/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Eşyanın tanımı | Örnek: endüstriyel bağlantı elemanı |
| Menşe ülke | Çin |
| Para birimi | USD · ABD doları |
| Kur (TL) · TCMB döviz satış | 50,8999 |
| Mal bedeli (FOB) | 100.000 |
| Navlun | 4.500 |
| Sigorta | 340 |
| Miktar ve birim (birim maliyet için) | 1.000 |
| Gümrük vergisi (%) | 6,5 |
| İlave gümrük vergisi (%) | 10 |
| ÖTV (%) · oransal ise | 0 |
| KDV oranı | %20 |
| Diğer vergi, resim ve harçlar (TL) | 0 |
| Beyanname öncesi giderler (TL) | 0 |
| Gümrük müşavirliği, liman, yurt içi nakliye (TL, KDV hariç) | 35.000 |
| İthalatta ödenen KDV | İndirilebilir (KDV mükellefi) |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Gümrüğe ödenecek vergiler | 2.123.865,52 TL | GV, İGV, ÖTV, harçlar ve KDV |
| Toplam maliyet | 6.251.842,53 TL | KDV hariç · ≈ 122.826,22 USD |
| Birim maliyet | 6.251,84 TL | 1 adet · ≈ 122,8262 USD · CIF'e göre ×1,172 |

**Sonuç** (ilk 14 satır / 15)

| Mal bedeli (FOB) | 100.000,00 USD |
| --- | --- |
| Navlun | 4.500,00 USD |
| Sigorta | 340,00 USD |
| CIF | 104.840,00 USD |
| Kur | 50,8999 TL |
| Gümrük kıymeti | 5.336.345,52 TL |
| Gümrük vergisi | 346.862,46 TL |
| İlave gümrük vergisi | 533.634,55 TL |
| Diğer vergi, resim ve harçlar | 0,00 TL |
| Beyanname öncesi giderler | 0,00 TL |
| ÖTV matrahı | 6.216.842,53 TL |
| ÖTV | 0,00 TL |
| KDV matrahı | 6.216.842,53 TL |
| KDV (%20) | 1.243.368,51 TL |

---

## Kâr dağıtımı ve temettü vergisi

`/hesaplama-merkezi/kar-dagitimi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Hesap şekli | Dönem kârından hesapla |
| Ticari bilanço net dönem kârı, vergi sonrası (TL) | 6.000.000 |
| Ödenmiş sermaye (TL) | 2.000.000 |
| Mevcut genel kanuni yedek akçe (TL) | 150.000 |
| Dağıtılabilir kârın dağıtılacak kısmı (%) | 100 |
| İkinci tertip yedek akçe | Ayrılsın (TTK 519/2-c) |
| (satır) | 1. ortak adı: Ortak A · 1. ortak payı (%): 60 · 1. ortak türü: Tam mükellef gerçek kişi · 1. ortak stopaj oranı (%): 15 |
| (satır) | 2. ortak adı: Ortak B · 2. ortak payı (%): 30 · 2. ortak türü: Tam mükellef gerçek kişi · 2. ortak stopaj oranı (%): 15 · 2. ortak diğer gelir matrahı: 450.000 |
| (satır) | 3. ortak adı: ABC Holding A.Ş. · 3. ortak payı (%): 10 · 3. ortak türü: Tam mükellef kurum · 3. ortak stopaj oranı (%): 0 |
| (satır) | 4. ortak türü: Tam mükellef gerçek kişi · 4. ortak stopaj oranı (%): 15 |
| (satır) | 5. ortak türü: Tam mükellef gerçek kişi · 5. ortak stopaj oranı (%): 15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Dağıtılacak brüt kâr payı | 5.236.363,64 TL | 3 ortak · yedek akçeler ayrıldıktan sonra |
| Şirketin keseceği stopaj | 706.909,09 TL | dağıtım kararını izleyen ayın muhtasar beyannamesiyle |
| Yıllık beyan farkı | 43.681,82 TL iade | Mart 2027 yıllık beyanname |
| Ortakların eline geçen net | 4.573.136,36 TL | toplam vergi yükü %12,67 (stopaj + beyan farkı) |

**Dağıtılabilir kâr hesabı**

| Net dönem kârı (vergi sonrası) | 6.000.000,00 |
| --- | --- |
| − Geçmiş yıl zararları | 0,00 |
| Yedek akçeye esas kâr | 6.000.000,00 |
| − Birinci tertip yedek akçe (%5, sermayenin %20'sine kadar) | -250.000,00 |
| Dağıtılabilir kâr | 5.750.000,00 |
| Dağıtıma ayrılan (%100) | 5.750.000,00 |
| − İkinci tertip yedek akçe | -513.636,36 |
| Ortaklara dağıtılacak brüt kâr payı | 5.236.363,64 |
| Şirkette kalan (olağanüstü yedek veya geçmiş yıl kârı) | 0,00 |

**Ortak bazında kâr payı, stopaj, beyan ve net tutar**

| Ortak | Pay | Brüt kâr payı | Stopaj | Eline geçen (stopaj sonrası) | Yıllık beyan | Beyan farkı | Nihai net |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ortak AGerçek kişi | %60,00 | 3.141.818,18 | 471.272,73 | 2.670.545,45 | Beyan gerekir (yarısı 1.570.909 TL) | 38.954,55 iade | 2.709.500,00 |
| Ortak BGerçek kişi | %30,00 | 1.570.909,09 | 235.636,36 | 1.335.272,73 | Beyan gerekir (yarısı 785.455 TL) | 4.727,27 iade | 1.340.000,00 |
| ABC Holding A.Ş.Kurum | %10,00 | 523.636,36 | 0,00 | 523.636,36 | İştirak kazancı istisnası (KVK 5/1-a) | – | 523.636,36 |
| Toplam | 5.236.363,64 | 706.909,09 | 4.529.454,55 |  | 43.681,82 iade | 4.573.136,36 |  |

---

## Kâr marjı ve kâr oranı

`/hesaplama-merkezi/kar-marji/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Birim maliyet | 6.178,57 |
| Para birimi | TL |
| Hesap yöntemi | Hedef kâr marjı (satış üzerinden %) |
| Hedef kâr marjı (%) | 25 |
| Satış üzerinden giderler (%) | 3 |
| KDV oranı | %20 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Satış fiyatı (KDV hariç) | 8.581,35 TL | KDV dahil: 10.297,62 TL |
| Birim kâr | 2.145,34 TL | Satış giderleri: 257,44 TL |
| Kâr marjı | %25,0 | kâr ÷ satış fiyatı |
| Kâr oranı (markup) | %34,7 | kâr ÷ maliyet |

**Senaryolar**

| Hedef kâr marjı | Satış fiyatı (KDV hariç) | KDV dahil | Birim kâr | Kâr oranı (markup) |
| --- | --- | --- | --- | --- |
| %10 | 7.101,80 TL | 8.522,17 TL | 710,18 TL | %11,5 |
| %15 | 7.534,84 TL | 9.041,81 TL | 1.130,23 TL | %18,3 |
| %20 | 8.024,12 TL | 9.628,94 TL | 1.604,82 TL | %26,0 |
| %25 | 8.581,35 TL | 10.297,62 TL | 2.145,34 TL | %34,7 |
| %30 | 9.221,75 TL | 11.066,10 TL | 2.766,52 TL | %44,8 |
| %35 | 9.965,44 TL | 11.958,52 TL | 3.487,90 TL | %56,5 |
| %40 | 10.839,60 TL | 13.007,52 TL | 4.335,84 TL | %70,2 |
| %50 | 13.145,89 TL | 15.775,07 TL | 6.572,95 TL | %106,4 |

---

## KDV tevkifatı

`/hesaplama-merkezi/kdv-tevkifati/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Matrah (KDV hariç tutar, TL) | 100.000 |
| KDV oranı | %20 |
| İşlem türü | Hizmet · Temizlik, çevre ve bahçe bakım hizmetleri — 9/10 |
| Tevkifat oranı | 9/10 |
| Tevkifat sınırı (KDV dahil, TL) | 12.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Hesaplanan KDV | 20.000,00 TL |  |
| Tevkif edilen KDV | 18.000,00 TL | Alıcı, 2 No.lu KDV beyannamesiyle beyan eder |
| Satıcıya ödenecek KDV | 2.000,00 TL |  |
| Alıcının satıcıya ödeyeceği toplam | 102.000,00 TL | Matrah + satıcıya ödenecek KDV |

---

## Kira geliri vergisi: götürü mü, gerçek gider mi?

`/hesaplama-merkezi/kira-geliri-vergisi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yıllık konut kira geliri (TL) | 300.000,00 |
| Yıllık işyeri kira geliri, brüt (stopajlı, TL) | 480.000,00 |
| Konut istisnası (58.000 TL) | Yararlanabiliyorum |
| Konut için giderler (TL) | 25.000,00 |
| İşyeri için giderler (TL) | 40.000,00 |
| Son 5 yılda alınan ve konut olarak kiraya verilen taşınmazın alış bedeli (TL) | 4.000.000,00 |
| Alış yılı | 2023 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Beyan durumu | Beyan gerekir | konut 300.000 (istisna 58.000) · işyeri beyana dahil, stopaj mahsup |
| Götürü gider (%15) | 128.199,00 TL | matrah 613.700,00 · 32.199,00 TL ödenecek |
| Gerçek gider | 91.210,38 TL | matrah 476.705,13 · 4.789,62 TL iade / mahsup |
| Avantajlı yöntem | Gerçek gider | 36.988,62 TL daha az vergi |

**Götürü gider ve gerçek gider yöntemiyle kira geliri vergisi**

| Kalem | Götürü gider | Gerçek gider |
| --- | --- | --- |
| Beyan edilen kira hasılatı | 780.000,00 | 780.000,00 |
| Konut istisnası | 58.000,00 | 58.000,00 |
| İndirilecek gider | 108.300,00 | 245.294,87 (toplam 265.000,00) |
| Konut alış bedelinin %5'i (gerçek gidere dahil) | – | 200.000,00 |
| Vergi matrahı | 613.700,00 | 476.705,13 |
| Hesaplanan gelir vergisi | 128.199,00 | 91.210,38 |
| Mahsup edilecek stopaj | 96.000,00 | 96.000,00 |
| Ödenecek / (iade) | 32.199,00 | (4.789,62) |
| Efektif oran (vergi ÷ brüt kira) | %16,4 | %11,7 |

---

## Kira stopajı ve brüt–net kira

`/hesaplama-merkezi/kira-stopaj/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Kiraya veren | Gerçek kişi (mülk sahibi) — stopaj |
| Sözleşmedeki tutar | Net (mülk sahibinin eline geçecek) |
| Aylık net kira (TL) | 40.000 |
| Ay sayısı | 12 |
| Stopaj oranı (%) | 20 |
| KDV oranı (%) | 20 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Aylık brüt kira | 50.000,00 TL | stopaj matrahı |
| Aylık stopaj | 10.000,00 TL | %20 · izleyen ayın 26'sına kadar |
| Kiraya verene aylık ödeme | 40.000,00 TL | mülk sahibinin hesabına |
| Kiracının aylık toplam maliyeti | 50.000,00 TL | brüt kira = gider |

**Aylık ve dönem toplamı**

| Kalem | Aylık | 12 ay |
| --- | --- | --- |
| Brüt kira (gider) | 50.000,00 TL | 600.000,00 TL |
| Stopaj (muhtasar ile vergi dairesine) | 10.000,00 TL | 120.000,00 TL |
| Mülk sahibine ödenecek net | 40.000,00 TL | 480.000,00 TL |

---

## CBM ve konteyner doluluğu

`/hesaplama-merkezi/konteyner/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Koli boyu (cm) | 60 |
| Koli eni (cm) | 40 |
| Koli yüksekliği (cm) | 40 |
| Koli brüt ağırlığı (kg) | 14,5 |
| Koli adedi | 500 |
| Koli yönü | Üst yüzey yukarı (yalnız yatay döndürme) |
| Kullanılabilir hacim oranı | %85 (paletsiz koli, yaygın) |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Toplam hacim | 48,000 m³ | 1.695,1 ft³ |
| Toplam brüt ağırlık | 7.250,00 kg |  |
| Koli hacmi | 0,0960 m³ | Desi (÷3.000): 32,0 |

**Araç seçenekleri**

| Araç | İç ölçü (m) | Hacim m³ | Azami yük kg* | Hacim doluluğu | Ağırlık doluluğu | Gereken adet | Tek araca sığan koli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 20′ standart konteyner | 5,90 × 2,35 × 2,39 | 33,2 | 28.200 | %170 | %26 | 2 | 225 |
| 40′ standart konteyner | 12,03 × 2,35 × 2,39 | 67,7 | 26.700 | %83 | %27 | 1 | 500 |
| 40′ HC konteyner | 12,03 × 2,35 × 2,70 | 76,4 | 26.500 | %74 | %27 | 1 | 600 |
| Tır (13,6 m tenteli dorse) | 13,60 × 2,45 × 2,70 | 90,0 | 24.000 | %63 | %30 | 1 | 816 |

---

## Kredi erken kapama

`/hesaplama-merkezi/kredi-erken-kapama/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Kullanılan kredi tutarı (TL) | 3.000.000 |
| Aylık faiz oranı (%) | 3 |
| Vade (ay) | 36 |
| Ödenmiş taksit sayısı | 12 |
| BSMV + KKDF (faiz üzerinden %) | 5 |
| Erken ödeme ücreti | Ticari, sabit faizli TL (01.07.2024 sonrası): TCMB azami formülü |
| Paranın alternatif getirisi, aylık net (%) | 2,5 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Kapama için ödenecek | 2.455.320,04 TL | kalan anapara 2.341.516,61 + ücret |
| Faiz tasarrufu | 916.778,72 TL | 24 kalan taksit (3.372.098,76 TL) yerine |
| Erken ödeme ücreti (BSMV dahil) | 113.803,44 TL | azami oran %4,63 · ağırlıklı kalan vade 12,5 ay |
| Kapatmak mı, devam mı? | Kapat | kapatmak, aylık %2,50 getiriye göre 104.172 TL daha kârlı |

**Erken kapama özeti**

| Kalem | Tutar (TL) |
| --- | --- |
| Aylık taksit (BSMV ve KKDF dahil) | 140.504,12 |
| Ödenmiş taksit sayısı | 12 |
| Kalan taksit sayısı | 24 |
| Kalan taksitler toplamı | 3.372.098,76 |
| Kalan anapara (kapama tutarı) | 2.341.516,61 |
| Erken ödeme ücreti | 108.384,22 |
| Ücretin BSMV'si (%5) | 5.419,21 |
| Toplam ödenecek | 2.455.320,04 |
| Faiz tasarrufu | 916.778,72 |

---

## Kredi hesaplama

`/hesaplama-merkezi/kredi-hesaplama/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Kredi türü | Bireysel ihtiyaç kredisi |
| Geri ödeme şekli | Eşit taksitli |
| Hesap yöntemi | Faiz oranına göre (taksiti bul) |
| Kredi tutarı (TL) | 100.000 |
| Vade (ay) | 12 |
| Aylık faiz oranı (%) | 2,49 |
| KKDF (faiz üzerinden %) | 15 |
| BSMV (faiz üzerinden %) | 15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Aylık taksit | 10.188,86 TL | 12 ay · vergili aylık oran %3,237 |
| Toplam faiz (KKDF ve BSMV dahil) | 22.266,36 TL | faiz 17.127,97 · KKDF 2.569,20 · BSMV 2.569,20 |
| Toplam ödeme | 122.841,36 TL | ödemeler 122.266,36 + tahsis 575,00 · ele geçen 99.425,00 TL |
| Yıllık maliyet oranı | %48,23 | yıllık nominal faiz %29,88 (aylık × 12) |

**Vadeye göre ödeme ve toplam faiz**

| Vade | Aylık taksit | Anapara | Toplam faiz | Toplam ödeme |
| --- | --- | --- | --- | --- |
| 12 ay (seçili) | 10.188,86 TL | 100.000,00 TL | 22.266,36 TL | 122.266,36 TL |
| 24 ay | 6.056,51 TL | 100.000,00 TL | 45.356,18 TL | 145.356,18 TL |
| 36 ay | 4.743,79 TL | 100.000,00 TL | 70.776,29 TL | 170.776,29 TL |
| 48 ay | 4.132,63 TL | 100.000,00 TL | 98.366,22 TL | 198.366,22 TL |
| 60 ay | 3.798,71 TL | 100.000,00 TL | 127.922,73 TL | 227.922,73 TL |
| 120 ay | 3.309,36 TL | 100.000,00 TL | 297.123,21 TL | 397.123,21 TL |

**Ödeme planı**

| Ay | Ödeme | Anapara | Faiz | KKDF | BSMV | Kalan anapara |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 10.188,86 | 6.951,86 | 2.490,00 | 373,50 | 373,50 | 93.048,14 |
| 2 | 10.188,86 | 7.176,90 | 2.316,90 | 347,53 | 347,53 | 85.871,24 |
| 3 | 10.188,86 | 7.409,21 | 2.138,19 | 320,73 | 320,73 | 78.462,03 |
| 4 | 10.188,86 | 7.649,05 | 1.953,70 | 293,06 | 293,06 | 70.812,98 |
| 5 | 10.188,86 | 7.896,65 | 1.763,24 | 264,49 | 264,49 | 62.916,34 |
| 6 | 10.188,86 | 8.152,26 | 1.566,62 | 234,99 | 234,99 | 54.764,07 |
| 7 | 10.188,86 | 8.416,15 | 1.363,63 | 204,54 | 204,54 | 46.347,92 |
| 8 | 10.188,86 | 8.688,58 | 1.154,06 | 173,11 | 173,11 | 37.659,34 |
| 9 | 10.188,86 | 8.969,83 | 937,72 | 140,66 | 140,66 | 28.689,51 |
| 10 | 10.188,86 | 9.260,18 | 714,37 | 107,16 | 107,16 | 19.429,33 |
| 11 | 10.188,86 | 9.559,94 | 483,79 | 72,57 | 72,57 | 9.869,39 |
| 12 | 10.188,86 | 9.869,39 | 245,75 | 36,86 | 36,86 | 0,00 |

**Kredi türlerine göre KKDF ve BSMV oranları**

| Kredi türü | BSMV | KKDF |
| --- | --- | --- |
| Bireysel ihtiyaç ve taşıt kredisi | %15 | %15 |
| Konut kredisi (adına kayıtlı konutu olmayan) | %0 | %0 |
| TL ticari kredi | %5 | %0 |
| Rotatif TL ticari kredi | %5 | %0 |
| Spot TL ticari kredi | %5 | %0 |
| Döviz cinsinden ticari kredi (yurt içi banka) | %5 | %1 |
| İstisna kapsamındaki ihracat kredisi | %0 | %0 |

---

## Kur farkı hesaplama

`/hesaplama-merkezi/kur-farki-hesaplama/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Değerleme tarihi | 2026-12-05 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Net kur farkı | -72.543,75 TL | net kur farkı gideri |
| Kur farkı geliri (646) | 314.634,00 TL | … / 646 Kambiyo Kârları |
| Kur farkı gideri (656) | 387.177,75 TL | 656 Kambiyo Zararları / … |
| Kurumlar vergisi etkisi | 18.135,94 TL | %25 vergi tasarrufu |

**Dövizli bakiyeler**

| # | Tür | Döviz | Döviz tutarı | Kayıtlı TL karşılığı | Değerleme kuru | Değerlenmiş TL | Kur farkı |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Alacak / banka / kasaBorç / kredi Alacak / banka / kasa | USDEURGBPCHFQARAEDSARCNYJPYRUB USD | 120.000 | 5.914.097,76 |  | 6.097.008,00 | +182.910,24 |
| 2 | Alacak / banka / kasaBorç / kredi Alacak / banka / kasa | USDEURGBPCHFQARAEDSARCNYJPYRUB EUR | 80.000 | 4.259.068,24 |  | 4.390.792,00 | +131.723,76 |
| 3 | Alacak / banka / kasaBorç / kredi Borç / kredi | USDEURGBPCHFQARAEDSARCNYJPYRUB USD | 200.000 | 9.856.829,60 |  | 10.161.680,00 | -304.850,40 |
| 4 | Alacak / banka / kasaBorç / kredi Borç / kredi | USDEURGBPCHFQARAEDSARCNYJPYRUB EUR | 50.000 | 2.661.917,65 |  | 2.744.245,00 | -82.327,35 |

---

## Kurumlar vergisi hesaplama

`/hesaplama-merkezi/kurumlar-vergisi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Ticari bilanço kârı, vergi öncesi (TL, ±) | 10.000.000 |
| Kanunen kabul edilmeyen giderler (TL) | 500.000 |
| Asgari vergide de düşülen istisnalar: iştirak kazancı, emisyon primi, teknokent, Ar-Ge vb. (TL) | 1.000.000 |
| Asgari vergide düşülmeyen indirim ve istisnalar: hizmet ihracatı, sponsorluk, bağış, yatırım indirimi vb. (TL) | 6.000.000 |
| Genel kurumlar vergisi oranı | %25 (genel) |
| Matrahın mal ihracatından elde edilen kısmı: 5 puan indirim (TL) | 2.000.000 |
| Yurt içi asgari kurumlar vergisi | Uygulanır (%10) |
| Geçmiş yıl zararları asgari vergi matrahında | Düşülür (Danıştay kararı) |
| Yıl içinde ödenen geçici vergi (TL) | 600.000 |
| Kesinti yoluyla ödenen vergiler: mevduat, repo stopajı vb. (TL) | 50.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Ödenecek kurumlar vergisi | 300.000,00 | mahsuplardan sonra ödenecek |
| Kurumlar vergisi matrahı | 3.500.000,00 | kurum kazancının %33,3'i |
| Hesaplanan kurumlar vergisi | 775.000,00 | ortalama oran %22,14 |
| Asgari kurumlar vergisi | 950.000,00 | asgari vergi devrede: fark 175.000,00 |

**Kurumlar vergisi hesap özeti** (ilk 14 satır / 18)

| Kalem | Tutar (TL) |
| --- | --- |
| Ticari bilanço kârı | 10.000.000,00 |
| + Kanunen kabul edilmeyen giderler | 500.000,00 |
| = Kurum kazancı | 10.500.000,00 |
| − Asgari vergide de düşülen istisnalar | -1.000.000,00 |
| − Geçmiş yıl zararları (mahsup edilen) | 0,00 |
| − Diğer indirim ve istisnalar (kullanılan) | -6.000.000,00 |
| = Kurumlar vergisi matrahı | 3.500.000,00 |
| ihracat kazancı, %20 | 2.000.000,00 |
| diğer, %25 | 1.500.000,00 |
| Hesaplanan kurumlar vergisi | 775.000,00 |
| Asgari vergi matrahı | 9.500.000,00 |
| Asgari kurumlar vergisi (%10) | 950.000,00 |
| Asgari vergi nedeniyle ilave | 175.000,00 |

---

## Leasing mi kredi mi?

`/hesaplama-merkezi/leasing-kredi-karsilastirma/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Varlık bedeli, KDV hariç (TL) | 5.000.000 |
| KDV oranı | %20 |
| Vade (ay) | 36 |
| KDV'nin indirimle geri dönüş süresi (ay) | 1 |
| Kurumlar vergisi oranı (%) | 25 |
| Paranın alternatif maliyeti, aylık (%) | 3 |
| Peşin kira (bedelin %'si) | 10 |
| Aylık faiz / kira oranı (%) | 3,1 |
| Dosya ve masraflar (TL) | 15.000 |
| Süre sonu devir bedeli (TL) | 1.000 |
| Peşinat (bedelin %'si) | 10 |
| Aylık faiz oranı (%) | 3 |
| BSMV (faiz üzerinden %) | 5 |
| KKDF (faiz üzerinden %) | 0 |
| Tahsis ücreti ve masraflar (TL) | 25.000 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Daha avantajlı seçenek | Leasing | bugünkü değerle 31.237 TL daha düşük maliyet |
| Leasing aylık kira (KDV hariç) | 209.204 TL | KDV dahil 251.045 TL · 36 ay |
| Kredi aylık taksit | 210.756 TL | BSMV ve KKDF dahil · 36 ay |
| Başlangıçta cepten çıkan | Leasing 615.000 TL | Kredi 1.525.000 TL (KDV dahil peşin ödeme − kredi) |

**Leasing ve kredi karşılaştırması**

| Kalem | Leasing | Kredi |
| --- | --- | --- |
| Peşin ödeme / peşinat (KDV hariç) | 500.000 | 500.000 |
| Toplam kira / taksit (KDV hariç) | 7.531.347 | 7.587.222 |
| Faiz (kredide BSMV ve KKDF dahil) | 3.031.347 | 3.087.222 |
| Masraflar ve devir bedeli | 16.000 | 25.000 |
| Toplam ödeme (KDV hariç) | 8.047.347 | 8.112.222 |
| Ödenen KDV (indirimle geri alınır) | 1.606.469 | 1.000.000 |
| Faiz ve masrafın vergi avantajı | -761.587 | -778.056 |
| Vergi sonrası toplam maliyet (faiz + masraf − avantaj) | 2.285.760 | 2.334.167 |
| Bugünkü değer: net nakit çıkışı | 4.586.191 | 4.617.428 |

---

## Mevduat net getirisi

`/hesaplama-merkezi/mevduat-net-getiri/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Anapara | 1.000.000 |
| Hesap türü | TL vadeli mevduat |
| Yıllık brüt faiz oranı (%) | 42 |
| Vade (gün) | 32 |
| Stopaj oranı (%) | 17,5 |
| Beklenen yıllık enflasyon (%) | 30 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Vade sonunda net faiz | 30.378,08 | brüt 36.821,92 · stopaj 6.443,84 |
| Vade sonu toplam | 1.030.378,08 | 32 gün sonra |
| Yıllık net bileşik getiri | %40,68 | net basit yıllık %34,65 |
| Reel net getiri | %8,22 | enflasyonun üzerinde |

**Vade yenilemesiyle bir yıllık birikim**

| Dönem | Dönem başı | Brüt faiz | Stopaj | Dönem sonu |
| --- | --- | --- | --- | --- |
| 1. vade | 1.000.000,00 | 36.821,92 | 6.443,84 | 1.030.378,08 |
| 2. vade | 1.030.378,08 | 37.940,50 | 6.639,59 | 1.061.678,99 |
| 3. vade | 1.061.678,99 | 39.093,06 | 6.841,28 | 1.093.930,76 |
| 4. vade | 1.093.930,76 | 40.280,63 | 7.049,11 | 1.127.162,28 |
| 5. vade | 1.127.162,28 | 41.504,28 | 7.263,25 | 1.161.403,31 |
| 6. vade | 1.161.403,31 | 42.765,10 | 7.483,89 | 1.196.684,52 |
| 7. vade | 1.196.684,52 | 44.064,22 | 7.711,24 | 1.233.037,50 |
| 8. vade | 1.233.037,50 | 45.402,81 | 7.945,49 | 1.270.494,81 |
| 9. vade | 1.270.494,81 | 46.782,06 | 8.186,86 | 1.309.090,01 |
| 10. vade | 1.309.090,01 | 48.203,20 | 8.435,56 | 1.348.857,65 |
| 11. vade | 1.348.857,65 | 49.667,53 | 8.691,82 | 1.389.833,36 |
| Toplam (352 gün) |  |  |  | 1.389.833,36 |

---

## 12 aylık nakit akış projeksiyonu

`/hesaplama-merkezi/nakit-akis-projeksiyonu/`

### Girdiler

| Alan | Değer |
| --- | --- |
| İlk ay | Ocak |
| Yıl | 2027 |
| Başlangıç nakdi: kasa ve banka (TL) | 1.500.000 |
| Önceki aydan ödenecek KDV (TL) | 180.000 |
| İlk ay satış, KDV hariç (TL) | 2.000.000 |
| Aylık satış artışı (%) | 2 |
| Satışlarda KDV oranı (%) | 20 |
| Peşin tahsilat (%) | 30 |
| 30 gün vadeli (%) | 50 |
| 60 gün vadeli (%) | 20 |
| 90 gün vadeli (%) | 0 |
| Mevcut müşteri alacakları, KDV dahil (TL) | 2.400.000 |
| Mevcut alacakların tahsil süresi (ay) | 2 |
| Mal ve malzeme alışı, satışın %'si | 55 |
| Alışlarda KDV oranı (%) | 20 |
| Alışların ödeme vadesi | 30 gün |
| Mevcut tedarikçi borçları, KDV dahil (TL) | 1.500.000 |
| Mevcut borçların ödeme süresi (ay) | 2 |
| Aylık personel maliyeti: ücret, SGK, vergiler (TL) | 450.000 |
| Ücret artışı ayı | Temmuz 2027 |
| Ücret artışı (%) | 15 |
| Aylık kira, brüt (TL) | 80.000 |
| Diğer aylık giderler, KDV hariç (TL) | 120.000 |
| Diğer giderlerin KDV oranı (%) | 20 |
| Mevcut kredilerin aylık taksiti (TL) | 150.000 |
| Kalan taksit sayısı | 8 |
| (satır) | 1. kalem ayı: Mayıs 2027 · 1. kalem açıklaması: Geçici vergi (1. dönem) · 1. kalem yönü: Çıkış · 1. kalem tutarı: 220.000 |
| (satır) | 2. kalem ayı: Nisan 2027 · 2. kalem açıklaması: Kurumlar vergisi · 2. kalem yönü: Çıkış · 2. kalem tutarı: 600.000 |
| (satır) | 3. kalem ayı: Haziran 2027 · 3. kalem açıklaması: Yeni makine · 3. kalem yönü: Çıkış · 3. kalem tutarı: 1.800.000 |
| (satır) | 4. kalem ayı: Ocak 2027 · 4. kalem yönü: Çıkış |
| (satır) | 5. kalem ayı: Ocak 2027 · 5. kalem yönü: Çıkış |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| 12. ay sonu nakit | 1.432.956 TL | Aralık 2027 sonu · ortalama aylık çıkışın 0,5 katı |
| En düşük nakit | -264.993 TL | Haziran 2027 sonu |
| Ek finansman ihtiyacı | 264.993 TL | ilk eksiye düşüş: Haziran 2027 |
| 12 aylık net nakit akışı | -67.044 TL | toplam giriş 31.915.029 · çıkış 31.982.073 |

**12 aylık nakit akış tablosu** (ilk 14 satır / 17)

| Kalem | Oca 27 | Şub 27 | Mar 27 | Nis 27 | May 27 | Haz 27 | Tem 27 | Ağu 27 | Eyl 27 | Eki 27 | Kas 27 | Ara 27 | Toplam |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dönem başı nakit | 1.500.000 | 1.666.000 | 1.750.400 | 1.873.488 | 1.415.038 | 1.355.419 | -264.993 | -133.313 | 18.351 | 340.398 | 683.236 | 1.047.280 |  |
| Satış tahsilatı | 720.000 | 1.934.400 | 2.453.088 | 2.502.150 | 2.552.193 | 2.603.237 | 2.655.301 | 2.708.407 | 2.762.576 | 2.817.827 | 2.874.184 | 2.931.667 | 29.515.029 |
| Mevcut alacak tahsilatı | 1.200.000 | 1.200.000 | – | – | – | – | – | – | – | – | – | – | 2.400.000 |
| Diğer girişler | – | – | – | – | – | – | – | – | – | – | – | – | 0 |
| Toplam giriş | 1.920.000 | 3.134.400 | 2.453.088 | 2.502.150 | 2.552.193 | 2.603.237 | 2.655.301 | 2.708.407 | 2.762.576 | 2.817.827 | 2.874.184 | 2.931.667 | 31.915.029 |
| Alış ödemeleri | – | 1.320.000 | 1.346.400 | 1.373.328 | 1.400.795 | 1.428.810 | 1.457.387 | 1.486.534 | 1.516.265 | 1.546.590 | 1.577.522 | 1.609.073 | 16.062.704 |
| Mevcut borç ödemeleri | 750.000 | 750.000 | – | – | – | – | – | – | – | – | – | – | 1.500.000 |
| Personel | 450.000 | 450.000 | 450.000 | 450.000 | 450.000 | 450.000 | 517.500 | 517.500 | 517.500 | 517.500 | 517.500 | 517.500 | 5.805.000 |
| Kira | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 80.000 | 960.000 |
| Diğer giderler (KDV dahil) | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 144.000 | 1.728.000 |
| KDV ödemesi | 180.000 | 156.000 | 159.600 | 163.272 | 167.017 | 170.838 | 174.735 | 178.709 | 182.763 | 186.899 | 191.117 | 195.419 | 2.106.369 |
| Kredi taksitleri | 150.000 | 150.000 | 150.000 | 150.000 | 150.000 | 150.000 | 150.000 | 150.000 | – | – | – | – | 1.200.000 |
| Diğer çıkışlar | – | – | – | 600.000 | 220.000 | 1.800.000 | – | – | – | – | – | – | 2.620.000 |

---

## Örtülü sermaye hesaplama

`/hesaplama-merkezi/ortulu-sermaye/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Dönem başı öz sermaye, VUK'a göre (TL, ±) | 2.000.000 |
| Ortaktan ve ilişkili kişilerden alınan borç, yıl içindeki en yüksek bakiye (TL) | 10.000.000 |
| Bu borçlara ait dönem faizi, kur farkı ve benzeri giderler (TL) | 3.000.000 |
| Borç veren | Gerçek kişi ortak veya dar mükellef: kâr payı stopajı |
| Kâr payı stopaj oranı (%) | 15 |
| Kurumlar vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Gider yazılamayacak faiz ve kur farkı | 1.200.000,00 | giderlerin %40,00'i KKEG ve dağıtılmış kâr payı |
| Örtülü sermaye tutarı | 4.000.000,00 | sınır 6.000.000,00 (öz sermaye × 3) · dikkate alınan borç 10.000.000,00 |
| Kurumlar vergisi etkisi | 300.000,00 | %25 oranla borç alan şirkette ek vergi |
| Kâr payı stopajı | 180.000,00 | dağıtılmış sayılan kâr payı üzerinden |

---

## Packing list ve taşıma ağırlığı

`/hesaplama-merkezi/packing-list/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Ekspres kargo hacim böleni | 5.000 (DHL, UPS, FedEx uluslararası) |
| Karayolu parsiyel oranı | 1 m³ = 333 kg (yaygın) |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Toplam koli | 20 |  |
| Brüt ağırlık | 229,40 kg |  |
| Net ağırlık | 216,60 kg |  |
| Toplam hacim | 1,470 m³ | = 1.470 dm³ · 51,9 ft³ |
| Yurt içi kargo desi | 490,0 | (boy × en × yükseklik) ÷ 3.000 |

**Koliler**

| # | Açıklama / koli işareti | Koli adedi | Boy (cm) | En (cm) | Yükseklik (cm) | Brüt kg / koli | Net kg / koli | Toplam brüt kg | Toplam m³ |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Koli A · tekstil | 12 | 60 | 40 | 40 | 14,5 | 13,8 | 174,00 | 1,152 | × |
| 2 | Koli B · aksesuar | 6 | 50 | 30 | 30 | 8,2 | 7,6 | 49,20 | 0,270 | × |
| 3 | Koli C · numune | 2 | 40 | 30 | 20 | 3,1 | 2,7 | 6,20 | 0,048 | × |
|  | Toplam | 20 |  |  |  |  | 216,60 net | 229,40 | 1,470 |  |

---

## Reel faiz

`/hesaplama-merkezi/reel-faiz/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Bakış açısı | Yatırım / mevduat getirisi |
| Yıllık nominal faiz (%) | 42 |
| Yıllık enflasyon (%) | 30 |
| Stopaj / vergi oranı (%) | 17,5 |
| Tutar (TL) | 1.000.000 |
| Süre (yıl) | 1 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Reel faiz (vergi öncesi) | %9,23 | enflasyonun üzerinde getiri |
| Reel faiz (vergi sonrası) | %3,58 | net nominal %34,65 (%17,5 stopaj) |
| Yaklaşık hesap (nominal − enflasyon) | %12,00 | Fisher ile fark 2,77 puan |
| Dönem sonu alım gücü | 1.035.769 TL | 1 yıl sonra, bugünkü fiyatlarla · nominal 1.346.500 TL |

---

## Şahıs şirketi mi, limited şirket mi?

`/hesaplama-merkezi/sahis-limited-karsilastirma/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yıllık ciro, KDV hariç (TL) | 12.000.000 |
| Yıllık giderler, personel hariç (TL) | 6.500.000 |
| Personel sayısı | 4 |
| Personelin ortalama aylık brüt ücreti (TL) | 45.000 |
| SGK işveren prim oranı | %21,75 (2 puan teşvikli, imalat dışı) |
| Kârın ortaklara dağıtılan kısmı (%) | 100 |
| Ortak sayısı (eşit pay) | 1 |
| Şahıs işletmesi · kuruluş (tek seferlik, TL) | 15.000 |
| Limited şirket · kuruluş (tek seferlik, TL) | 35.000 |
| Şahıs işletmesi · yıllık işletme maliyeti (TL) | 90.000 |
| Limited şirket · yıllık işletme maliyeti (TL) | 150.000 |
| Kurumlar vergisi oranı (%) | 25 |
| Kâr payı stopajı (%) | 15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Şahıs işletmesi · vergi + işletme maliyeti | 945.570,00 TL | efektif %32,9 · elde kalan 1.924.630,00 TL |
| Limited şirket · vergi + işletme maliyeti | 1.069.576,25 TL | efektif %37,3 · ortakların eline geçen 1.800.623,75 TL |
| Fark | Şahıs 124.006,25 TL avantajlı | ilk yıl kuruluş maliyetleriyle: şahıs 144.006,25 TL avantajlı · kârın tamamı dağıtıldığında |
| Şirkette kalan kâr | 0,00 TL | kârın tamamı dağıtılıyor |

**Şahıs işletmesi ve limited şirket vergi kalemleri** (ilk 14 satır / 15)

| Kalem | Şahıs işletmesi | Limited şirket |
| --- | --- | --- |
| Vergi ve işletme maliyeti öncesi kâr | 2.870.200,00 | 2.870.200,00 |
| Yıllık işletme maliyeti (gider) | 90.000,00 | 150.000,00 |
| Ortak müdür ücreti (gider) | – | 0,00 |
| Vergi matrahı | 2.780.200,00 | 2.720.200,00 |
| Gelir vergisi / kurumlar vergisi | 855.570,00 | 680.050,00 |
| Dağıtılan kâr payı (brüt) | – | 2.040.150,00 |
| Kâr payı stopajı | – | 306.022,50 |
| Yıllık beyan farkı (kâr payı) | – | 66.496,25 mahsup / iade |
| Ücret gelir ve damga vergisi | – | 0,00 |
| Toplam vergi | 855.570,00 | 919.576,25 |
| Toplam yük (vergi + işletme maliyeti) | 945.570,00 | 1.069.576,25 |
| Kuruluş maliyeti (ilk yıl, tek seferlik) | 15.000,00 | 35.000,00 |
| Sahip / ortakların eline geçen | 1.924.630,00 | 1.800.623,75 |

**Kâr seviyesine göre şahıs ve limited toplam yük**

| Yıllık kâr | Şahıs vergi | Şahıs oran | Limited yük | Limited oran | Kâr şirkette kalırsa |
| --- | --- | --- | --- | --- | --- |
| 250.000 TL | 114.000 | %45,6 | 186.250 | %74,5 | %70,0 |
| 500.000 TL | 163.200 | %32,6 | 276.875 | %55,4 | %47,5 |
| 750.000 TL | 230.700 | %30,8 | 367.500 | %49,0 | %40,0 |
| 1.000.000 TL | 298.200 | %29,8 | 458.125 | %45,8 | %36,3 |
| 1.500.000 TL | 466.000 | %31,1 | 586.688 | %39,1 | %32,5 |
| 2.000.000 TL | 641.000 | %32,1 | 762.313 | %38,1 | %30,6 |
| 2.870.200 TL | 945.570 | %32,9 | 1.069.576 | %37,3 | %28,9 |
| 3.000.000 TL | 991.000 | %33,0 | 1.119.063 | %37,3 | %28,7 |
| 5.000.000 TL | 1.691.000 | %33,8 | 1.881.563 | %37,6 | %27,3 |
| 7.500.000 TL | 2.671.500 | %35,6 | 2.834.688 | %37,8 | %26,5 |
| 10.000.000 TL | 3.671.500 | %36,7 | 3.787.813 | %37,9 | %26,1 |
| 15.000.000 TL | 5.671.500 | %37,8 | 5.707.500 | %38,1 | %25,8 |
| 20.000.000 TL | 7.671.500 | %38,4 | 7.707.500 | %38,5 | %25,6 |

---

## Serbest meslek makbuzu hesaplama

`/hesaplama-merkezi/serbest-meslek-makbuzu/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Bilinen tutar | Brüt ücret |
| Tutar (TL) | 10.000 |
| Gelir vergisi stopajı | %20 kesilir (müşteri şirket, kurum veya işletme) |
| KDV oranı (%) | %20 |
| KDV tevkifatı | Yok |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Tahsil edilecek | 10.000,00 | KDV dahil, kesintiler sonrası |
| Brüt ücret | 10.000,00 | makbuzdaki brüt ücret |
| Gelir vergisi stopajı | 2.000,00 | müşteri keser, sizin adınıza öder |
| Net ücret | 8.000,00 | KDV hariç elinize geçen |

**Serbest meslek makbuzu dökümü**

| Makbuz satırı | Tutar (TL) |
| --- | --- |
| Brüt ücret | 10.000,00 |
| Gelir vergisi stopajı (%20) | -2.000,00 |
| Net ücret | 8.000,00 |
| KDV (%20) | 2.000,00 |
| Tahsil edilecek tutar | 10.000,00 |
| Müşterinin vergi dairesine ödeyeceği (stopaj + tevkif KDV) | 2.000,00 |
| Müşterinin toplam maliyeti (brüt + KDV) | 12.000,00 |

---

## Şirket değerleme

`/hesaplama-merkezi/sirket-degerleme/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Özkaynaklar (bilanço, TL) | 18.000.000 |
| Varlıkların piyasa değeri ile kayıtlı değeri farkı (TL, ±) | 6.000.000 |
| Son 12 ay FAVÖK / EBITDA (TL) | 9.000.000 |
| Çarpan, alt | 4 |
| Çarpan, üst | 6 |
| Net borç (finansal borçlar − nakit, TL, ±) | 5.000.000 |
| 1. yıl serbest nakit akışı (TL) | 6.000.000 |
| 2–5. yıl yıllık büyüme (%) | 25 |
| İskonto oranı (AOSM, %) | 38 |
| Uç dönem büyüme (%) | 18 |
| Pay oranı (%) | 100 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Net aktif değer | 24.000.000 TL | özkaynak 18.000.000 + düzeltme 6.000.000 |
| FD/FAVÖK çarpanı | 31 Mn – 49 Mn TL | çarpan 4,0–6,0 · firma değeri 36 Mn – 54 Mn |
| İndirgenmiş nakit akışı | 30.279.588 TL | aralık 26,2 Mn – 35,8 Mn · uç değerin payı %49 |
| Genel değer aralığı | 24 Mn – 49 Mn TL | 3 yöntem · tüm sonuçların en düşüğü ve en yükseği |

**İndirgenmiş nakit akışı hesap tablosu**

| Yıl | Serbest nakit akışı | İskonto çarpanı | Bugünkü değer |
| --- | --- | --- | --- |
| 1. yıl | 6.000.000 | 0,7246 | 4.347.826 |
| 2. yıl | 7.500.000 | 0,5251 | 3.938.248 |
| 3. yıl | 9.375.000 | 0,3805 | 3.567.254 |
| 4. yıl | 11.718.750 | 0,2757 | 3.231.208 |
| 5. yıl | 14.648.438 | 0,1998 | 2.926.819 |
| Uç değer | 86.425.781 | 0,1998 | 17.268.232 |
| Firma değeri |  |  | 35.279.588 |
| − Net borç |  |  | 5.000.000 |
| Özkaynak değeri |  |  | 30.279.588 |

**İskonto oranı ve uç dönem büyümeye göre özkaynak değeri**

| İskonto ↓ · uç büyüme → | %17,0 | %18,0 | %19,0 |
| --- | --- | --- | --- |
| %36,0 | 33.155.439 | 34.407.454 | 35.806.765 |
| %38,0 | 29.317.919 | 30.279.588 | 31.342.485 |
| %40,0 | 26.158.009 | 26.911.588 | 27.736.936 |

---

## Şirketim ne kadar eder?

`/hesaplama-merkezi/sirketim-ne-kadar-eder/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Sektör | Makine |
| Yıllık ciro, KDV hariç (TL) | 60.000.000 |
| Yıllık FAVÖK / EBITDA (TL, ±) | 9.000.000 |
| Beklenen yıllık reel büyüme, enflasyon hariç (%) | 8 |
| Net borç: finansal borçlar − nakit (TL, ±) | 6.000.000 |
| Değerlenen pay oranı (%) | 100 |
| Firma değeri / FAVÖK çarpanı (baz) | 16,22 |
| Firma değeri / satış çarpanı (baz) | 3,43 |
| Halka açık olmama (likidite) iskontosu (%) | 30 |
| Ölçek ve ülke riski iskontosu (%) | 30 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Tahmini özkaynak değeri | 65,5 Mn – 90,8 Mn TL | orta nokta 78.141.672 TL |
| Firma değeri (borç dahil) | 71,5 Mn – 96,8 Mn TL | net borç 6.000.000 TL düşülmeden |
| Uygulanan FAVÖK çarpanı | 8,66x | baz 16,22x · iskonto ve büyüme düzeltmesi sonrası |
| FAVÖK marjınız | %15,0 | sektör faaliyet marjı %16,1 · sektörün altında |

**Değer hesabının adımları**

| Sektör | Makine |
| --- | --- |
| Baz FAVÖK çarpanı | 16,22x |
| Likidite iskontosu | %30 |
| Ölçek ve ülke iskontosu | %30 |
| Büyüme düzeltmesi (reel %8,0) | × 1,09 |
| Uygulanan FAVÖK çarpanı | 8,66x |
| Uygulanan satış çarpanı (marj düzeltmesi × 0,93) | 1,71x |
| FAVÖK yöntemi (ağırlık %75) | 77.967.918 TL |
| Satış yöntemi (ağırlık %25) | 102.662.933 TL |
| Firma değeri (orta nokta) | 84.141.672 TL |
| − Net borç | 6.000.000 TL |
| Özkaynak değeri (orta nokta) | 78.141.672 TL |

---

## Şirketimden nasıl para çekmeliyim?

`/hesaplama-merkezi/sirketten-para-cekme/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Şirketin ayırabileceği yıllık tutar, vergi öncesi (TL) | 3.000.000 |
| Sigortalılık durumunuz | Ortak / müdür, Bağ-Kur'lu (4/b): ücrete SGK kesilmez |
| Asgari ücret istisnası | Uygulanır (başka işverenden ücret almıyorum) |
| Kurumlar vergisi oranı (%) | 25 |
| Kâr payı stopajı (%) | 15 |
| SGK işveren oranı (4/a için, %) | 21,75 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Tamamı ücret veya huzur hakkı | 2.145.619,57 TL | net · toplam vergi ve prim %28,5 |
| Tamamı kâr payı | 1.973.750,00 TL | net · toplam vergi %34,2 · beyan iade |
| En verimli karma | 2.192.629,57 TL | 1.500.000 TL ücret + 1.500.000 TL kâr payı |
| Karmanın kazancı | 47.010,00 TL | tek yöntemin en iyisine göre fazladan net |

**Ödeme şekillerine göre vergi ve net tutar**

| Kalem | Ücret / huzur hakkı | Kâr payı | En verimli karma |
| --- | --- | --- | --- |
| Şirketin ayırdığı tutar | 3.000.000,00 | 3.000.000,00 | 3.000.000,00 |
| Brüt ücret / huzur hakkı | 3.000.000,00 | – | 1.500.000,00 |
| SGK işveren payı | – | – | – |
| SGK işçi payı | – | – | – |
| Gelir vergisi (istisna sonrası) | 834.618,80 | – | 309.618,80 |
| Damga vergisi | 19.761,63 | – | 8.376,63 |
| Kurumlar vergisi | – | 750.000,00 | 375.000,00 |
| Brüt kâr payı | – | 2.250.000,00 | 1.125.000,00 |
| Kâr payı stopajı | – | 337.500,00 | 168.750,00 |
| Yıllık beyan farkı (eksi: iade) | – | -61.250,00 | -54.375,00 |
| Toplam vergi ve prim | 854.380,43 | 1.026.250,00 | 807.370,43 |
| Ortağın eline geçen net | 2.145.619,57 | 1.973.750,00 | 2.192.629,57 |
| Toplam yük oranı | %28,5 | %34,2 | %26,9 |

---

## Tapu harcı hesaplama

`/hesaplama-merkezi/tapu-harci/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Beyan edilecek satış bedeli (TL) | 5.000.000 |
| Emlak vergisi değeri (TL) | 3.200.000 |
| Harç oranı, her taraf için (binde) | 20 |
| Harcı kim ödeyecek | Kanuni dağılım: her taraf kendi payını |
| Taşınmaz adedi | 1 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Toplam tapu harcı | 200.000,00 | matrahın %4,0'i · döner sermaye dahil 200.000,00 |
| Alıcının ödeyeceği | 100.000,00 | harç 100.000,00 |
| Satıcının ödeyeceği | 100.000,00 | kendi payı |
| Harca esas matrah | 5.000.000,00 | beyan edilen bedel |

---

## Taşıma şekli karşılaştırma

`/hesaplama-merkezi/tasima-karsilastirma/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Brüt ağırlık (kg) | 294 |
| Hacim (m³) | 1,47 |
| Para birimi | USD · ABD doları |
| Malın değeri (fatura bedeli) | 25.000 |
| Yıllık finansman maliyeti (%) | 12 |
| Yön | İhracat / diğer |
| Ekspres kargo | evet |
| Hava kargo | evet |
| Karayolu parsiyel | evet |
| Deniz yolu LCL | evet |
| Deniz yolu FCL | evet |

### Sonuçlar


**Teklifler ve sonuç** (ilk 14 satır / 18)

| Kalem | Ekspres kargo ✓ | Hava kargo ✓ | Karayolu parsiyel ✓ | Deniz yolu LCL ✓ | Deniz yolu FCL ✓ |
| --- | --- | --- | --- | --- | --- |
| Esas birim |  |  |  |  |  |
| Hacimsel ağırlık / karşılık | 294,00 kg | 245,00 kg | 489,51 kg | 0,294 t · 1,470 m³ | doluluk %5 (hacim) |
| Fiyatlandırmaya esas birim | 294,00 kg | 294,00 kg | 489,51 kg | 1,470 W/M | 1 × 20′ |
| Teklif |  |  |  |  |  |
| Konteyner tipi |  |  |  |  | 20′40′40′ HC 20′ |
| Birim fiyat | 9 | 3,2 | 0,35 | 85 | 1.800 |
| Asgari ücret |  | 150 | 150 | 85 |  |
| Sabit masraflar |  | 180 | 100 | 250 | 400 |
| Transit süre (gün) | 3 | 6 | 9 | 28 | 25 |
| Maliyet |  |  |  |  |  |
| Navlun | 2.646,00 USD | 1.120,80 USD | 271,33 USD | 374,95 USD | 2.200,00 USD |
| Yoldaki stokun finansman maliyeti | 24,66 USD | 49,32 USD | 73,97 USD | 230,14 USD | 205,48 USD |
| Navlun üzerinden gümrük vergisi |  |  |  |  |  |

---

## Cost of setting up a company in Türkiye

`/hesaplama-merkezi/turkiyede-is-kurma-maliyeti/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Company type | Limited company (Ltd. Şti.) |
| Share capital (TRY) | 100000 |
| Trade registry, publication, chamber registration and notary (estimate, TRY) | 17000 |
| Translation, apostille and notarisation of foreign documents (TRY) | 12000 |
| Number of Turkish employees | 5 |
| Average monthly gross salary (TRY) | 45000 |
| Employer social security rate | 21.75% (non-manufacturing, 2-point incentive) |
| Number of foreign employees needing a work permit | 1 |
| Office type | Private office |
| Monthly office rent (TRY) | 60000 |
| Other annual costs: e-signature, registered e-mail (KEP), e-seal, software, insurance (TRY) | 40000 |
| Expected annual pre-tax profit (TRY) | 3000000 |
| Share of profit distributed to shareholders (%) | 50 |
| Dividend withholding rate (%; may be a treaty rate) | 15 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Set-up costs (one-off) | 29,040 TL | 29,040 TL |
| Annual operating costs | 4,704,700 TL | 4,704,700 TL |
| Annual tax | 918,750 TL | 918,750 TL |
| Total cash needed in year one | 5,652,490 TL | 5,652,490 TL |

**Cost of setting up a company in Türkiye** (ilk 14 satır / 19)

| Item | TL | USD | EUR |
| --- | --- | --- | --- |
| Set-up |  |  |  |
| Competition Authority fee (0.04% of capital) | 40 | 1 | 1 |
| Trade registry, publication, chamber and notary | 17,000 | 334 | 309 |
| Translation, apostille and notarisation | 12,000 | 236 | 218 |
| Set-up advisory service | 0 | 0 | 0 |
| Total set-up costs | 29,040 | 571 | 528 |
| Capital paid in before registration (not a cost) | 0 | 0 | 0 |
| Annual operations |  |  |  |
| Staff cost (gross salary + employer social security) · 6 people | 3,944,700 | 77,499 | 71,743 |
| Office rent | 720,000 | 14,145 | 13,095 |
| Accounting and advisory | 0 | 0 | 0 |
| Other annual costs | 40,000 | 786 | 727 |
| Annual operating costs | 4,704,700 | 92,430 | 85,565 |

---

## Uluslararası proje kârlılığı

`/hesaplama-merkezi/uluslararasi-proje-karliligi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Para birimi | USD · ABD doları |
| Kur (TCMB döviz alış) | 50,8084 |
| Proje ülkesi | Cezayir |
| Sözleşme bedeli (KDV hariç) | 2.500.000 |
| İşin niteliği | Yurt dışında inşaat, onarım, montaj veya teknik hizmet |
| Proje ülkesinde işyeri (şube, şantiye) oluşuyor mu? | Evet, işyeri oluşuyor |
| Yerel stopaj (bedel üzerinden, %) | 0 |
| Yerel kurumlar vergisi (kâr üzerinden, %) | 23 |
| Stopaj yerel kurumlar vergisinden düşülüyor mu? | Evet, mahsup ediliyor |
| Diğer yerel vergi ve harçlar (bedelin %'si) | 1 |
| Türkiye kurumlar vergisi oranı (%) | 25 |
| Asgari kurumlar vergisi kontrolü | Hayır, şirketin diğer kazançları karşılıyor |
| Malzeme ve ekipman | 820.000 |
| Navlun, gümrük ve sigorta | 95.000 |
| Türkiye'den giden ekip ücretleri | 310.000 |
| Yerel işçilik ve taşeron | 420.000 |
| Konaklama, seyahat, harcırah | 85.000 |
| Teminat mektubu ve sigorta | 30.000 |
| Finansman gideri | 45.000 |
| Diğer doğrudan giderler | 40.000 |
| Genel gider payı (doğrudan giderin %'si) | 5 |
| Beklenmeyen giderler (doğrudan giderin %'si) | 4 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Şirkette kalan net kâr | 357.241,50 USD | 18.150.869,03 TL |
| Net kâr marjı | %14,3 | vergi öncesi marj %18,6 |
| Toplam vergi (yerel + Türkiye) | 131.708,50 USD | vergi öncesi kârın %28,4'i |
| Vergi öncesi proje kârı | 463.950,00 USD | 23.572.557,18 TL |

**Proje kârlılık özeti**

| Kalem | USD | TL | Bedele oranı |
| --- | --- | --- | --- |
| Sözleşme bedeli | 2.500.000,00 | 127.021.000,00 | %100,0 |
| Doğrudan proje giderleri | -1.845.000,00 | -93.741.498,00 | %-73,8 |
| Genel gider payı | -92.250,00 | -4.687.074,90 | %-3,7 |
| Beklenmeyen giderler | -73.800,00 | -3.749.659,92 | %-3,0 |
| Diğer yerel vergi ve harçlar | -25.000,00 | -1.270.210,00 | %-1,0 |
| Vergi öncesi proje kârı | 463.950,00 | 23.572.557,18 | %18,6 |
| Yerel kurumlar vergisi (stopaj mahsubundan sonra) | -106.708,50 | -5.421.688,15 | %-4,3 |
| Şirkette kalan net kâr | 357.241,50 | 18.150.869,03 | %14,3 |

---

## Vergi borcu taksitlendirme

`/hesaplama-merkezi/vergi-borcu-taksitlendirme/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Borçlu | Defter tutan faal mükellef · bilanço esası |
| Dönen varlıklar toplamı (I. grup) | 4.200.000,00 |
| Stoklar (15 grubu) | 2.600.000,00 |
| Kısa vadeli yabancı kaynaklar (III. grup) | 3.900.000,00 |
| Kayıtlarda yer almayan vergi borcu (varsa) | 450.000,00 |
| KDV ve bağlı gecikme zammı / ceza (TL) | 300.000,00 |
| Diğer kapsamdaki borçlar (TL) | 700.000,00 |
| Tecil faizi (yıllık %) | 18 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Likidite oranı | 0,3678 | (4.200.000,00 − 2.600.000,00) ÷ 4.350.000,00 |
| Azami taksit (diğer borçlar) | 60 ay | oran 0,30 ile 0,50 arası · KDV en çok 36 ay |
| Toplam tecil faizi | 403.500,00 TL | KDV 83.250,00 · diğer 320.250,00 · toplam ödeme 1.403.500,00 TL |
| İlk taksit (Şubat 2027) | 20.300,00 TL | KDV 36 ay · diğer 60 ay; taksit tutarı azalarak ilerler |

**Ödeme planı** (ilk 14 satır / 62)

| Ay | KDV anapara | KDV faiz | Diğer anapara | Diğer faiz | Toplam |
| --- | --- | --- | --- | --- | --- |
| 1. taksit · Şubat 2027 | 8.333,33 | 125,00 | 11.666,67 | 175,00 | 20.300,00 |
| 2. taksit · Mart 2027 | 8.333,33 | 250,00 | 11.666,67 | 350,00 | 20.600,00 |
| 3. taksit · Nisan 2027 | 8.333,33 | 375,00 | 11.666,67 | 525,00 | 20.900,00 |
| 4. taksit · Mayıs 2027 | 8.333,33 | 500,00 | 11.666,67 | 700,00 | 21.200,00 |
| 5. taksit · Haziran 2027 | 8.333,33 | 625,00 | 11.666,67 | 875,00 | 21.500,00 |
| 6. taksit · Temmuz 2027 | 8.333,33 | 750,00 | 11.666,67 | 1.050,00 | 21.800,00 |
| 7. taksit · Ağustos 2027 | 8.333,33 | 875,00 | 11.666,67 | 1.225,00 | 22.100,00 |
| 8. taksit · Eylül 2027 | 8.333,33 | 1.000,00 | 11.666,67 | 1.400,00 | 22.400,00 |
| 9. taksit · Ekim 2027 | 8.333,33 | 1.125,00 | 11.666,67 | 1.575,00 | 22.700,00 |
| 10. taksit · Kasım 2027 | 8.333,33 | 1.250,00 | 11.666,67 | 1.750,00 | 23.000,00 |
| 11. taksit · Aralık 2027 | 8.333,33 | 1.375,00 | 11.666,67 | 1.925,00 | 23.300,00 |
| 12. taksit · Ocak 2028 | 8.333,33 | 1.500,00 | 11.666,67 | 2.100,00 | 23.600,00 |
| 13. taksit · Şubat 2028 | 8.333,33 | 1.625,00 | 11.666,67 | 2.275,00 | 23.900,00 |

---

## Yatırım geri dönüş süresi, NBD ve İVO

`/hesaplama-merkezi/yatirim-geri-donus-suresi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yatırım tutarı, KDV hariç (TL) | 10.000.000 |
| Yıllık nakit katkı, vergi öncesi (TL) | 3.500.000 |
| Katkının yıllık artışı (%) | 10 |
| Ekonomik ömür (yıl) | 6 |
| Ömür sonu hurda / satış değeri (TL) | 1.000.000 |
| İskonto oranı, yıllık (%) | 30 |
| Amortisman süresi (yıl, VUK) | 5 |
| Kurumlar vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Net bugünkü değer (NBD) | -319.040 TL | beklenen getirinin altında · iskonto %30,0 |
| İç verim oranı (İVO) | %28,61 | iskonto oranının altında |
| Geri dönüş süresi | 2,9 yıl | iskontolu: ömür içinde dönmüyor |
| Kârlılık endeksi | 0,97 | 1'in altı |

**Yıllık nakit akış tablosu**

| Yıl | Nakit katkı | Amortisman | Vergi | Vergi sonrası nakit | Bugünkü değer | Kümülatif (iskontolu) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | -10.000.000 |  |  | -10.000.000 | -10.000.000 | -10.000.000 |
| 1 | 3.500.000 | 2.000.000 | 375.000 | 3.125.000 | 2.403.846 | -7.596.154 |
| 2 | 3.850.000 | 2.000.000 | 462.500 | 3.387.500 | 2.004.438 | -5.591.716 |
| 3 | 4.235.000 | 2.000.000 | 558.750 | 3.676.250 | 1.673.305 | -3.918.411 |
| 4 | 4.658.500 | 2.000.000 | 664.625 | 3.993.875 | 1.398.367 | -2.520.045 |
| 5 | 5.124.350 | 2.000.000 | 781.088 | 4.343.263 | 1.169.767 | -1.350.278 |
| 6 | 5.636.785 | 0 | 1.409.196 | 4.977.589 | 1.031.238 | -319.040 |

---

## Yeniden değerleme (VUK mük. 298/Ç)

`/hesaplama-merkezi/yeniden-degerleme/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Yeniden değerleme oranı (%) | 27,83 |
| Kurumlar / gelir vergisi oranı (%) | 25 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Değer artışı (522 hesap) | 2.641.067,00 TL | vergilendirilmez |
| 2026 amortismanı | 588.018,00 TL | değerleme olmadan: 460.000,00 TL |
| 2026 vergi etkisi | 32.004,50 TL | ek amortisman × vergi oranı |
| Kalan ömür boyunca vergi etkisi | 660.266,75 TL | kıymet elde tutulursa |

**Kıymet listesi**

| Kıymet | Hesap | Maliyet (31.12.2025) | Birikmiş amortisman (31.12.2025) | Amortisman oranı (%) | Sonradan eklenen kur farkı / faiz |  |
| --- | --- | --- | --- | --- | --- | --- |
| Üretim makinesi | 251 Yeraltı ve Yerüstü Düzenleri252 Binalar253 Tesis, Makine ve Cihazlar254 Taşıtlar255 Demirbaşlar264 Özel Maliyetler 253 Tesis, Makine ve Cihazlar | 2.000.000 | 600.000 | 10 |  | × |
| Hizmet binası | 251 Yeraltı ve Yerüstü Düzenleri252 Binalar253 Tesis, Makine ve Cihazlar254 Taşıtlar255 Demirbaşlar264 Özel Maliyetler 252 Binalar | 8.500.000 | 680.000 | 2 |  | × |
| Ofis demirbaşları | 251 Yeraltı ve Yerüstü Düzenleri252 Binalar253 Tesis, Makine ve Cihazlar254 Taşıtlar255 Demirbaşlar264 Özel Maliyetler 255 Demirbaşlar | 450.000 | 180.000 | 20 |  | × |

**Kıymet bazında döküm**

| Kıymet | Yeni maliyet | Yeni birikmiş amortisman | Değer artışı | 2026 amortismanı (önce) | 2026 amortismanı (sonra) | Ek amortisman |
| --- | --- | --- | --- | --- | --- | --- |
| Üretim makinesi | 2.556.600,00 TL | 766.980,00 TL | 389.620,00 TL | 200.000,00 TL | 255.660,00 TL | 55.660,00 TL |
| Hizmet binası | 10.865.550,00 TL | 869.244,00 TL | 2.176.306,00 TL | 170.000,00 TL | 217.311,00 TL | 47.311,00 TL |
| Ofis demirbaşları | 575.235,00 TL | 230.094,00 TL | 75.141,00 TL | 90.000,00 TL | 115.047,00 TL | 25.047,00 TL |

**Yevmiye kaydı**

| Hesap | Borç | Alacak |
| --- | --- | --- |
| 252 Binalar | 2.365.550,00 TL |  |
| 253 Tesis, Makine ve Cihazlar | 556.600,00 TL |  |
| 255 Demirbaşlar | 125.235,00 TL |  |
| 257 Birikmiş Amortismanlar (−) |  | 406.318,00 TL |
| 522 MDV Yeniden Değerleme Artışları |  | 2.641.067,00 TL |
| Toplam | 3.047.385,00 TL | 3.047.385,00 TL |

---

## Yıllık izin hakkı

`/hesaplama-merkezi/yillik-izin/`

### Girdiler

| Alan | Değer |
| --- | --- |
| İşe giriş tarihi | 2018-03-15 |
| Doğum tarihi | 1977-06-10 |
| Hesap tarihi (bugün ya da çıkış tarihi) | 2026-12-05 |
| Kullanılan toplam izin (iş günü) | 60 |
| Son aylık brüt ücret (TL) | 60.000 |
| Yer altı işi | Hayır |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Hizmet süresi | 8 yıl 8 ay | 20 gün · işe giriş 15.03.2018 |
| Hak edilen toplam izin | 130 gün | 8 hizmet yılı için |
| Kalan izin | 70 gün | kullanılan 60 gün düşüldü · sonraki hak: 15.03.2027 (20 gün) |
| Kullanılmayan izin ücreti (brüt) | 140.000,00 TL | 70 gün × 2.000,00 TL günlük brüt · sözleşme sona ererse |

**Hizmet yıllarına göre yıllık izin hakkı**

| Hizmet yılı | Hak kazanma tarihi | Yaş | İzin (iş günü) | Dayanak |
| --- | --- | --- | --- | --- |
| 1. yıl | 15.03.2019 | 41 | 14 | 1–5 yıl |
| 2. yıl | 15.03.2020 | 42 | 14 | 1–5 yıl |
| 3. yıl | 15.03.2021 | 43 | 14 | 1–5 yıl |
| 4. yıl | 15.03.2022 | 44 | 14 | 1–5 yıl |
| 5. yıl | 15.03.2023 | 45 | 14 | 1–5 yıl |
| 6. yıl | 15.03.2024 | 46 | 20 | 5–15 yıl |
| 7. yıl | 15.03.2025 | 47 | 20 | 5–15 yıl |
| 8. yıl | 15.03.2026 | 48 | 20 | 5–15 yıl |
| 9. yıl | 15.03.2027 | 49 | 20 | henüz hak kazanılmadı |
| Toplam hak | 130 |  |  |  |

---

## Yurt dışı ödemelerde stopaj ve gross-up

`/hesaplama-merkezi/yurt-disi-odeme-stopaj/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Ödemenin niteliği | Serbest meslek (danışmanlık, mühendislik, tasarım vb.) |
| Tutar şekli | Karşı tarafa NET tutar ödenecek (gross-up) |
| Net tutar (karşı tarafa ödenecek) | 10.000 |
| Para birimi | USD · ABD doları |
| İç mevzuat stopaj oranı (%) | 20 |
| Sorumlu sıfatıyla KDV | %20 hesaplansın |
| Kur (TCMB döviz alış) | 50,8084 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Brüt bedel (stopaj matrahı) | 12.500,00 USD | 635.105,00 TL |
| Kesilecek stopaj | 2.500,00 USD | oran %20 · 127.021,00 TL |
| Karşı tarafa ödenecek net | 10.000,00 USD | 508.084,00 TL |
| Sorumlu sıfatıyla KDV (2 no.) | 2.500,00 USD | 127.021,00 TL |

**Özet**

| Kalem | USD | TL |
| --- | --- | --- |
| Brüt bedel | 12.500,00 | 635.105,00 |
| Stopaj (muhtasar beyan) | 2.500,00 | 127.021,00 |
| Yabancı kuruma transfer edilecek net | 10.000,00 | 508.084,00 |
| Sorumlu sıfatıyla KDV (2 no.) | 2.500,00 | 127.021,00 |
| Şirkete toplam maliyet (brüt; KDV indirilebiliyorsa hariç) | 12.500,00 | 635.105,00 |

**Dar mükellef kurumlara yapılan ödemelerde stopaj oranları**

| Ödeme | Oran |
| --- | --- |
| Serbest meslek kazançları | %20 |
| Gayrimaddi hak (telif, lisans, marka vb.) bedelleri | %20 |
| Gayrimenkul kira bedelleri | %20 |
| Kâr payı (22.12.2024'ten itibaren) | %15 |
| İnternet ortamında reklam hizmeti | %15 |
| Mal tedarikinden doğan vade farkı | %5 |
| Yabancı devlet, uluslararası kurum ve yabancı bankalardan alınan kredi faizi | %0 |

---

## Yurt dışı proje teklif maliyeti

`/hesaplama-merkezi/yurt-disi-proje-teklifi/`

### Girdiler

| Alan | Değer |
| --- | --- |
| Para birimi | EUR · Euro |
| Satılacak ekipman ve malzeme maliyeti | 120.000 |
| Geri dönecek ekipmanın kullanım bedeli | 15.000 |
| Navlun ve sigorta (gidiş + dönüş) | 9.500 |
| Gümrük, komisyoncu, ATA karnesi | 2.500 |
| Yerel nakliye, vinç, depo | 3.000 |
| Kişi sayısı | 6 |
| Görev süresi (gün) | 10 |
| Kişi başı günlük işveren maliyeti | 150 |
| Kişi başı günlük harcırah | 60 |
| Kişi başı uçak bileti | 450 |
| Kişi başı gecelik konaklama | 110 |
| Kişi başı vize ve seyahat sağlık sigortası | 120 |
| Yerel personel ve taşeron | 4.000 |
| Kur riski tamponu (%) | 3 |
| Beklenmeyen giderler (%) | 5 |
| Teminat mektubu (teklifin %’si) | 10 |
| Teminat komisyonu (yıllık %) | 3 |
| Teminat süresi (ay) | 6 |
| Karşı ülke vergisi, mahsup edilemeyen (%) | 0 |
| Tahsilat vadesi (gün) | 60 |
| Finansman maliyeti (yıllık %) | 8 |
| Hedef kâr marjı (%) | 20 |

### Sonuçlar

| Sonuç | Değer | Açıklama |
| --- | --- | --- |
| Teklif fiyatı | 241.977 EUR | hedef marja göre |
| Toplam maliyet | 193.582 EUR | doğrudan maliyet: 175.960 EUR |
| Kâr | 48.395 EUR | kâr oranı (markup): %25,0 |
| Başabaş teklif | 192.862 EUR | kâr sıfır olduğunda |

**Maliyet dökümü**

| Kalem | Tutar | Teklifteki payı |
| --- | --- | --- |
| Ekipman ve malzeme | 135.000 EUR | %55,8 |
| Navlun, gümrük, yerel lojistik | 15.000 EUR | %6,2 |
| Ekip işveren maliyeti | 9.000 EUR | %3,7 |
| Harcırah | 3.600 EUR | %1,5 |
| Uçak, vize, sigorta | 3.420 EUR | %1,4 |
| Konaklama | 5.940 EUR | %2,5 |
| Yerel personel ve taşeron | 4.000 EUR | %1,7 |
| Kur ve beklenmeyen gider tamponu | 14.077 EUR | %5,8 |
| Teminat mektubu masrafı | 363 EUR | %0,2 |
| Tahsilat vadesi finansman maliyeti | 3.182 EUR | %1,3 |
| Kâr | 48.395 EUR | %20,0 |
| Teklif fiyatı | 241.977 EUR | %100 |

**Marj senaryoları**

| Hedef kâr marjı | Teklif fiyatı | Kâr | Kâr oranı (markup) |
| --- | --- | --- | --- |
| %0 | 192.862 EUR | 0 EUR | %0,0 |
| %10 | 214.646 EUR | 21.465 EUR | %11,1 |
| %15 | 227.494 EUR | 34.124 EUR | %17,6 |
| %20 | 241.977 EUR | 48.395 EUR | %25,0 |
| %25 | 258.431 EUR | 64.608 EUR | %33,3 |
| %30 | 277.285 EUR | 83.185 EUR | %42,9 |
| %35 | 299.106 EUR | 104.687 EUR | %53,8 |

