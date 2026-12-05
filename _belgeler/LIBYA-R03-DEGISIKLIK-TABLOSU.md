# SNS-D002-R03 · Değişiklik tablosu

**Hazırlayan:** Claude · 06.12.2026
**Son taslak:** `16-LIBYA-YAZISI-R03-TASLAK.pdf` (dal `taslak/libya-r02`, commit 1a416cc)
**Durum:** Canlı sitede değişiklik yok.
**Korunanlar:** URL ve canonical aynı (`/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/`); genel tasarım korundu.

## P0 · Teknik ve mevzuat

| # | R03 talebi | Uygulama | Dayanak / doğrulama |
|---|---|---|---|
| 1 | Brüt 100.000 ve net 98.800 USD farkının İBKB ve %35 satış matrahına etkisi | (b) adımı ikiye ayrıldı. Bedel 100.000 USD olarak gelir ve İBKB düzenlenir; 1.200 USD komisyon (vergileri dâhil varsayımı) aynı gün döviz hesabından ayrıca tahsil edilir (b2). İBKB ve %35 satış 100.000 USD üzerinden hesaplanır. Komisyon bedelden kesilerek eksik gönderilseydi: eksiklik bankaya belgelendirilir, İBKB'ye not edilir, satış İBKB tutarı üzerinden yapılır | Tebliğ 2018-32/48 md. 7 (indirim ve mahsup; eksik gönderimin aracı bankaya belgelendirilmesi; İBKB'ye gider türü ve tutarı notu): ikincil kaynaklardan (muhasebetr, K. Çoban) |
| 2 | Aritmetik korunur | Tutarlar değişmedi; yalnız kayıt ikiye bölündü. 4.180.000 = 4.100.000 + 80.000; 50.160 = 1.200 × 41,80. Toplam etki önceki tek kayıtla aynı | Elle kontrol |
| 3 | VUK 280 değerleme kuru | Yıl sonu: borsada rayici olmayan yabancı paralar için HMB'nin VUK genel tebliğiyle ilan ettiği döviz alış kuru (2025 sonu: 590 sıra no.lu Tebliğ, RG 24.01.2026); ilan edilmezse TCMB kurları. Geçici vergi dönemleri: TCMB döviz alış kuru | 590 sıra no.lu VUK GT md. 3–4; 217 seri no.lu GVK GT 3.1 (İSMMMO duyurusu) |
| 4 | UCP 600 md. 14/b ve 14/c | 14/c: orijinal taşıma belgesi içeren sunum, yüklemeden itibaren en geç 21 takvim günü ve her durumda geçerlilik süresi içinde; akreditif daha kısa süre öngörebilir. 14/b: amir, teyit eden ve görevli bankanın her biri için sunumu izleyen günden itibaren en fazla 5 banka iş günü inceleme süresi. Bu süre sunum süresi değildir | ICC UCP 600 |
| 5 | Rezervin kendiliğinden vesaik mukabiline dönüşmesi | İfade kaldırıldı. Yerine: banka ödeme yükümlülüğünden kurtulabilir, ödeme çoğu zaman alıcının rezervi kabulüne bağlı kalır (md. 16), güvence zayıflar | UCP 600 md. 16 |
| 6 | "Tek güvenceli yöntem" | Kaldırıldı. Güvence, belge uyumuna ve amir bankanın ödeme gücüne bağlı; teyitle güçlenir | — |
| 7 | Mal mukabilinde risk | "Tahsilat riski ağırlıklı olarak ihracatçıdadır" eklendi; ihracat kredi sigortası notu | — |
| 8 | 555 ifadesi | "449 sayılı kararın açıkça yürürlükten kaldırıldığına ilişkin bir hüküm içermiyor" (yazı gövdesi ve SSS) | R03 |
| 9 | 180 gün genel kural | "Genel kural olarak" ifadesi eklendi; Genelgedeki özel süreler ve bankalarca verilebilecek ek süreler saklı; vadeli satışlar bankayla değerlendirilir. Eski "vade 180 günü aşarsa" maddesi yerine kesinti/mahsup maddesi | Genelge md. 4/1; Tebliğ md. 3 |
| 10 | %35 ve 31.01.2027 | Metin: "31 Ocak 2027 (dahil) tarihine kadar İBKB'ye veya DAB'a bağlanan bedellerin en az %35'i…; oran belgenin düzenlendiği tarihe göre uygulanır; bu tarih yurda getirme için ayrı bir son tarih değildir." Kısaca kutusu da düzeltildi | **TCMB İhracat Genelgesi geçici md. 4/1 resmî metni** (tcmb.gov.tr PDF); HMB 30.07.2026 / 4922313 |

## P1 · İçerik ve SEO

| # | R03 talebi | Uygulama |
|---|---|---|
| 11 | Bağlantılı içindekiler | 8 başlık; ara başlıklara id verildi. Kırık çapa 0 |
| 12 | Tabloda doğrudan bağlantı | **428:** Libya hukuk arşivi kaydı (lawsociety.ly/?p=244356) · **449:** Müşavirlik 08.10.2026 + arşiv kaydı · **465:** Müşavirlik 29.10.2026 · **555:** arşiv kaydı + Libya Herald · **CBL 96/2015:** Ticaret Bakanlığı Libya Pazar Bilgileri 2026 PDF · **TCMB:** Genelge resmî PDF · **Tebliğ 2018-32/48 ve VUK 590:** bağlantısız, adıyla |
| 13 | Son kontrol tarihi ve doğrulama düzeyi | Tablo başında son kontrol 06.12.2026 ve üç düzeyin tanımı (resmî metin / resmî açıklama / arşiv + basın); tabloya "Doğrulama" sütunu eklendi |
| 14 | 7 soruluk SSS | Akreditif zorunluluğu, 555, PTS, İBKB, %50 serbesti, CoI–CoC farkı, teyitli akreditif. FAQPage yapılandırılmış verisi otomatik üretiliyor (7 soru) |
| 15 | URL, canonical, tasarım | Değişmedi |
| 16 | İç bağlantılar | Teyit paragrafında Incoterms ve FOB · CFR · CIF araçları; dönem sonu değerlemede kur farkı aracı; ihracat teşvikleri yazısı bağlantısı korundu; "Bu konuda hesaplayın" kutusu (4 araç) duruyor |

## Teknik yan değişiklik

`sayfala.py`'de yazı ara başlık dönüşümü artık `<h3 id="...">` biçimini de ara başlık yapıyor; sınıflı h3'ler (SSS soruları) korunuyor. Diğer yazıların çıktısı değişmedi. Tek fark: "Yeniden değerleme oranı 2026" yazısında önceden var olan `<h3 class="yz-alt">…</h2>` kapanış hatası düzeldi.

## Testler

- 1280 ve 390 piksel genişlikte yatay taşma yok.
- İçindekiler çapalarında kırık bağlantı yok; başlık kapanış uyumsuzluğu 0.
- Yapılandırılmış veri: Article ve FAQPage (7 soru).

## Açık denetimler (yayımlanmadı)

- TCMB Genelgesi md. 8/4–8/5 güncel konsolide metni
- 23.11.2026 tarihli PTS kayıt rehberi
- CoI yeni uygulamasının kapsamı (Bureau Veritas 31.08.2026 duyurusu)
- Libya kararlarının imzalı nüshaları
- 449 madde numaraları: Claude doğrulayamadı (laws.ly bağlantısı "sayfa bulunamadı" veriyor)
- PTS yıllık hacim referans dönemi: "önceki yıl" ifadesi müşavirlik metniyle aynı tutuldu; takvim yılı mı, 12 ay mı belirsiz

## Sonraki adım

Serdar Bey onayıyla `main`'e birleştirme ve yayın. Sosyal medya duyuru metni ayrıca onaya sunulacak. Ardından İngilizce ve Arapça sürümler ve Libya ülke rehberi.
