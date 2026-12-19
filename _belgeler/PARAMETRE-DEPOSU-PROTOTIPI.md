# SNS-D011 · Merkezî parametre deposu prototipi

> Dal: `taslak/d011-parametre-deposu` · Tarih: 19.12.2026 · Talimat: SNS-MASTER-R09 madde 1–2, **R10 madde 1** · **Ana dala birleştirilmeyecek (R10).**
> **Canlıya bağlı değil.** Hiçbir hesaplama aracı bu depoyu okumuyor; `sayfala.py` çıktısı değişmedi (derleme farkı 0). Canlı motorlar, `HM.sayi`, A1 Plus tasarımı aynı.

## 1. Ne var

| Dosya | Görev |
|---|---|
| `kaynak/parametreler/vergi-parametreleri.json` | Depo: 14 kod, 35 dönem kaydı (2025 geçmişi korunur; 2027 ilan edilmemiş dönemler `ilan_edilmedi`) |
| `araclar/parametre_deposu.py` | Sorgu kuralı (Python) |
| `araclar/parametre_deposu.js` | Aynı kural (tarayıcı / Node); ileride araçlara `HM.P.al` olarak gömülecek |
| `araclar/parametre_deposu_testi.py` | Şema, çakışma, tahmin yasağı, araçlarla eşlik, sorgu davranışı, Python = JS |
| `araclar/mevzuat_envanter_testi.py` | 38 P kodunun envanter ↔ belge ↔ site eşliği (R09 madde 1) |

## 2. Sorgu kuralı

`al(depo, kod, tarih)` tarihi kapsayan kaydı döndürür:
- `yururlukte` → değer + dayanak
- `ilan_edilmedi` → değer boş; araç "Bu yılın tutarı henüz ilan edilmedi" demeli ve hesap yapmamalı
- `kayit_yok` → depoda o dönem yok

**Önceki yıla veya en yakın kayda düşülmez.** Bugünkü `TR[yil]||TR[2026]` türü sessiz geri düşüşlerin yerini bu kural alacak.

Kayıt türleri: yıllık (`gecerlilik_bitis` = 31 Aralık) ve süresiz (`gecerlilik_bitis` = null; ör. gecikme zammı, damga oranı, 2027'den itibaren %12,5 üretim kazancı oranı).

## 3. Tahmin yasağı nasıl korunuyor

- `ilan_edilmedi` kaydında değer doluysa test hata verir.
- 2027 ve sonrası başlayan `yururlukte` kayıt yalnız `kaynak_teyidi: "resmi"` ve dayanakta RG tarih-sayısıyla kabul edilir. Bugün tek örnek: P-20u (7582 sayılı Kanun, RG 04.06.2026/33270).
- Deneme: P-03'e 2027 için 42.939 TL (basındaki hesaplama) yazıldığında test 3 hatayla durdu.

## 4. Kaynak teyidi

- `resmi`: P-15 (VUK 585 ve 599 tebliğleri), P-20u 2027.
- `arac_kaydi`: değer sitede yayındaki araçta ve aracın kaynak listesinde yazılı; bağımsız teyit ChatGPT denetiminde yapılacak.

## 5. Test sonuçları (19.12.2026)

- `parametre_deposu_testi.py`: 270 kontrol, **0 hata**. Python/JS sorgu eşliği 150/150. 2026 tarifesiyle elle hesaplanan 5 örnek (190.000 → 28.500; 400.000 → 70.500; 1.000.000 → 232.500; 5.300.000 → 1.737.500; 6.300.000 → 2.137.500) iki dilde de birebir.
- Eşlik: depodaki 2025/2026 değerleri 14 canlı aracın sabitleriyle birebir (deger-artis TR/IST, kar-dagitimi, kira-geliri, hizmet-ihracati, para-cekme, sahis-limited, huzur-hakki, issizlik-maasi, arac-al-kirala, amortisman, kdv-tevkifat, yeniden-degerleme, gecikme-zammi).
- `mevzuat_envanter_testi.py`: 38 kod, 112 site kontrolü, 2 tahmin yasağı kuralı, **0 hata**. Bozma denemeleri (asgari ücret, SGK tavanı, deger-artis'e 2027 tahmini) testi düşürdü.

## 5a. R10 düzeltmeleri (19.12.2026)

| Bulgu (ChatGPT R10) | Düzeltme | Test |
|---|---|---|
| P-16'da 2018–2019'daki üç oran değişikliği eksik | 05.09.2018 %2 (CK 62), 01.07.2019 %2,5 (CK 1266, RG 29.06.2019/30816), 02.10.2019 %2 (CK 1592, RG 02.10.2019/30906) eklendi; tüm P-16 kayıtları karar numarası ve RG ile `resmi` | Her değişiklik için önceki gün / değişiklik günü / sonraki gün: 9 değişiklik × 3 = 27 sınır günü, Python ve JS |
| Canlı gecikme-zammi aracında aynı eksik | Araç 05.09.2018–29.12.2019 arasında %1,4 uyguluyor (düşük hesap). Düzeltme ayrı dalda: `taslak/gecikme-zammi-oranlari` | Test, araç ile depo arasındaki farkın tam olarak bu üç kayıt olduğunu doğruluyor |
| 30.02.2026 gibi tarihler kabul ediliyordu | Gerçek takvim doğrulaması (Python `datetime.date`, JS `Date.UTC` geri dönüş kontrolü) | 13 geçersiz tarih + `None`/`null`, 2026.5, `True` iki motorda da reddediliyor |
| Arapça / Farsça rakamlar | İki motorda da ٠-٩ ve ۰-۹ önce ASCII'ye çevriliyor, sonra doğrulanıyor | `٢٠٢٦-١١-٢٧` → %3,2; `۲۰۲۶-۱۱-۲۶` → %3,7; `٢٠٢٦-٠٢-٣٠` reddediliyor; iki motor aynı |
| Negatif / geçersiz matrah sessizce 0 vergi | `tarife_vergi` / `tarifeVergi` negatif, NaN, sonsuz, metin, `null`, `true` için hata veriyor; 0 matrah 0 | 7 geçersiz matrah iki motorda reddediliyor (eski motor −5 için 0 dönüyordu) |
| Resmî teyidi olmayan kayıtlar | `arac_kaydi` → `teyit_bekliyor`; sorgu sonucunda `teyit` alanı dönüyor; `resmi` kayıtta numaralı dayanak (RG / sayılı / Sıra No) zorunlu | Özet: resmi 13 · teyit_bekliyor 14 |

Test özeti (R10): 338 kontrol, 0 hata; Python/JS 150/150; envanter testi 0 hata.

## 6. Sonraki adımlar (her biri ayrı onay)

1. Depo kapsamını Y sınıfındaki diğer kodlara genişletmek (P-26, P-27, P-37 türev).
2. `sayfala.py`'nin depoyu her sayfaya küçük bir `HM.P` nesnesi olarak gömmesi (ağ isteği yok).
3. Pilot: tek araç (öneri: `kira-geliri`) depodan okusun; 54 araç dökümü önceki sürümle birebir olmalı.
4. Yıl seçimi ve "ilan edilmedi" uyarısı.
5. 2027 değerleri ilan edildikçe yalnız depoya kayıt eklenmesi.

Bu prototip İthalat 2.0 motorunu ve `HM.sayi` fonksiyonunu kapsamaz.
