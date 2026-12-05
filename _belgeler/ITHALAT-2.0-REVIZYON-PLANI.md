# SNS İthalat Maliyeti 2.0 · Revizyon planı (SNS-D003 + SNS-D007-R01 yanıtı)

> Hazırlayan: Claude · 06.12.2026 · Dayanak: ChatGPT "SNS-D003 + SNS-D007-R01 – Bağımsız Denetim Bulguları" (06.12.2026) ve `17-SNS-ITHALAT-2.0-DENETIM-PAKETI.md`
> Durum: **Plan. Canlı hesap motorunda değişiklik yok.** Açık mevzuat denetimleri tamamlanıp Serdar Bey onayı alınmadan motora müdahale edilmeyecek.
> Revizyon: **R03 güncellemesi 06.12.2026** (ChatGPT "SNS-D003 + SNS-D007-R03"): D007-29…31, VUK/TMS 2 tablosu (§13), HM.sayi envanteri (§14), TR/EN/AR/FA sayı testleri (§15), birleşik bulgu tablosu (§2), açık mevzuat listesi (§10), URL'den tutarların kaldırılması ilk geliştirme aşamasına (§11). Değişiklik özeti §16.
> ⚠️ **D007-23…28 (R02 denetimi) bu plana işlenemedi:** R02 metni Claude'a ulaşmadı (oturumdaki ekler yalnız R01 ve R03). Satırlar §2'de yer tutucu olarak açıldı; metin gelince doldurulacak.
> İşaretler: ✅ **Kabul** · ⚖️ **Kabul, kapsam notuyla** · ❌ **İtiraz** · 🔎 **Açık araştırma** · ⏳ **Metin bekleniyor**

## 0. Özet

| Grup | Bulgu | ✅ | ⚖️ | ❌ | 🔎 | ⏳ |
|---|---|---|---|---|---|---|
| A. Matematik | 1 | 1 | – | – | – | – |
| B. Kod ve test (D007-13…31) | 19 | 11 | 2 | – | – | 6 |
| C. Mevzuat | 8 | 5 | 1 | – | 2 | – |
| D. Mimari | 12 | 11 | 1 | – | – | – |
| E. Dört sonuç ekranı | 1 | – | 1 | – | – | – |
| F. Raporlama ve güvenlik | 3 | 3 | – | – | – | – |

İtiraz edilen bulgu yok. ChatGPT'nin iki düzeltmesi Claude'un paketteki kendi hatalarını kapatıyor:
- "En büyük kaleme ekleme" ile "en büyük kalan" yöntemi karıştırılmıştı (D-12).
- Miktar oranında dağıtımda farklı birimler toplanıyordu (D-11).

## 1. Matematik denetimi (A)

| # | Bulgu | Karar | Not |
|---|---|---|---|
| A-1 | S1–S4 kuruşu kuruşuna doğru; S5 sınır kontrolü kodda var | ✅ | Claude 06.12.2026'da S1'i yerel kopyada yeniden çalıştırdı. Sonuç değişmedi: vergiler 2.123.865,52 TL, maliyet 6.251.842,53 TL, birim maliyet 6.251,84 TL. Aritmetik onayı mevzuat onayı değildir |

## 2. Birleşik bulgu tablosu D007-13…31

**Test yöntemi:**
- R01 bulguları mevcut aracın depodaki kopyasında, `localhost`'ta test edildi (Playwright, 06.12.2026). Canlı site kullanılmadı.
- Test betiği `araclar/ithalat_d007_bulgu_testi.js` yalnız ölçer, araçta değişiklik yapmaz.
- Ortak girdi: kur 50,0000; mal bedeli 1.000; diğer alanlar 0.

| # | Denetim | Bulgu | Kanıt (bugünkü davranış) | Karar | 2.0 çözümü | Test |
|---|---|---|---|---|---|---|
| D007-13 | R01 | CIF aktarımından sonra navlun ve sigorta tekrar eklenebiliyor | `#cif=1000` + navlun 100 → maliyet **55.000 TL** (beklenen 50.000 TL); aktarım notu görünüyor | ✅ | CIF aktarımında navlun ve sigorta kilitli, "CIF'e dahil" yazar; kilit açık onayla açılır; motor `kiymetTuru: 'CIF'` taşır | N-01 |
| D007-14 | R01 | Negatif girdiler motorda engellenmiyor | Negatif mal bedeli → "–"; **negatif gider kabul** (50.000 → 45.000 TL) | ⚖️ kısmen doğrulandı | Tutar ve oranlar ≥ 0, oran ≤ 100 (maktu hariç); hatalı alan işaretlenir, hesap yapılmaz | N-02 |
| D007-15 | R01 | Kısmen geçersiz sayı kabul ediliyor | "1000abc" → 50.000 TL hesaplandı; §15: "1.50.0" → 1,5 | ✅ | Katı ayrıştırıcı; artık karakter hata | N-03, §15 |
| D007-16 | R01 | Türkçe ve İngilizce biçimler karışıyor | "1,500" → 1,5; "1,500.50" → **1,5005** (§15); okunamayan değer sessizce 0 sayılıyor (`z()`) | ✅ | Tek görünür biçim kuralı; belirsiz girişte onay; okunan değer alan altında; okunamayan değer 0 sayılmaz, hata verir | N-04, §15 |
| D007-17 | R01 | Gümrük kıymeti ile fiilî ödeme bedeli aynı kabul ediliyor | Kod: maliyet gümrük kuruyla çevrilen CIF'ten başlıyor | ✅ | §5 kur ve bedel modeli | N-19 |
| D007-18 | R01 | Farklı vergi türleri tek harç alanında | Kod: damga, KKDF, EMY, damping, maktu ÖTV aynı alanda | ✅ | Her yük ayrı veri türü (D-6) | N-12…N-18 |
| D007-19 | R01 | %0 oran ile istisna ayrışmıyor | Tek seçenek "%0 / istisna" | ✅ | Ayrı seçenekler, istisnada dayanak | N-05 |
| D007-20 | R01 | Kur geçerlilik tarihi kontrolü yok | Tarih yalnız üst kur bandında | ✅ | Kur altında kaynak ve tarih; tescil tarihiyle uyuşmazlık uyarısı (GK md. 30) | N-06 |
| D007-21 | R01 | "Örnek" düğmesi tercihleri sıfırlamıyor | KDV 10, indirilemez, EUR, kur 99, GTİP kaldı | ✅ | "Örnek" tam senaryo yükler | N-07 |
| D007-22 | R01 | "Temizle" işlem bilgilerini silmiyor | Tanım, GTİP, menşe, birim, kur, KDV ve indirim kaldı | ⚖️ | Her şey silinir, seçimler varsayılana döner; kur son TCMB kuruna döner | N-08 |
| D007-23 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-24 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-25 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-26 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-27 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-28 | R02 | _R02 metni bekleniyor_ | – | ⏳ | – | – |
| D007-29 | R03 | İndirilemeyen KDV'nin stok maliyetine otomatik eklenmesi genel kural olmamalı | Eski N-17 "stok maliyetine eklenir" diyordu | ✅ | Sınıflandırma kullanıcı seçimi ve iki görünüm (§13): VUK'ta işin mahiyetine göre maliyet veya gider; TMS 2'de geri alınamayan vergiler stok maliyetinde. Varsayılan yok; seçim raporda yazılır | N-17 (yeni) |
| D007-30 | R03 | Maktu ve oransal vergiler her durumda toplanmamalı | Eski N-18 "ikisi toplanır" diyordu | ✅ | Birleşim türü parametresi: `toplam` (karma), `buyuk` (hangisi yüksekse / asgari maktu), `azami` (tavan); tarife satırından gelir, varsayılan yok | N-18a–d (yeni) |
| D007-31 | R03 | "Stok maliyeti ≤ nakit çıkışı" genel doğrulama kuralı olmamalı | Eski N-19 bu eşitsizliği kuruyordu | ✅ | Eşitsizlik yerine **mutabakat**: nakit − stok maliyeti = kalem kalem açıklanan farklar (indirilebilir KDV, gider yazılanlar, ödeme/muhasebe kuru farkı, teminat, finansman); kalan fark ≤ 1 kuruş | N-19 (yeni) |

## 3. Mevzuat bulguları (C)

| # | Bulgu | Claude kontrolü | Karar | 2.0 davranışı |
|---|---|---|---|---|
| C-1 | KKDF yalnız ödeme şekline göre belirlenemez; 2015/7511 sayılı BKK sıfır oranlı GTİP'ler ve diğer istisnalar | Doğrulandı. 2015/7511 sayılı BKK (RG 10.04.2015, 29322) ekli listedeki malların kabul kredili, vadeli akreditif ve mal mukabili ithalatında KKDF %0 (TÜRMOB sirküleri, EY Gümrükte Gündem) | ✅ | KKDF = ödeme şekli × GTİP istisna kontrolü. Liste otomatik eşlenmez; kullanıcı "listede / değil / bilmiyorum" seçer. "Bilmiyorum"da iki senaryo gösterilir |
| C-2 | Vesaik mukabili, ithalattan önce ödeme şartı sağlanınca KKDF dışında kalabilir; 2009/110 Genelge; güncel uygulama teyit edilecek | Genelge metni bu oturumda okunmadı | 🔎 | Kesinleşene kadar vesaik mukabili için otomatik oran yok. Kullanıcı ödeme tarihini girer; tescilden önce veya tescil günü ödenmişse "KKDF uygulanmayabilir, teyit edin" uyarısı |
| C-3 | KKDF matrahı, kur türü ve tarihi kesinleşmeden otomatik hesap yok; kısmi peşin/kısmi vadeli desteklensin | — | ✅ | KKDF kesinleşene kadar **bilgi amaçlı tahmin**, "kesinleşmemiş" etiketiyle ve toplamlardan ayrı. Ödeme planı tablosu: tutar, ödeme şekli, ödeme tarihi; kısmi peşin/vadeli |
| C-4 | Damga vergisi 2026: 1.605,80 TL; DVK (1) sayılı tablo IV/2-c; 71 Seri No.lu Tebliğ; beyanname bazında | Tutar KPMG ve muhasebetr ile tutarlı. Tablo yeri muhasebetr listesindeki sıralamayla uyumlu (b. vergi beyannameleri, c. gümrük idarelerine verilen beyannameler) | ✅ | Parametre: beyanname başına 1.605,80 TL (01.01.2026–31.12.2026). Beyanname sayısı girdisi. KDV matrahına girişi 🔎 (C-4a) |
| C-4a | Damga vergisinin KDV matrahına dahil olup olmadığı | Paketteki açık nokta; R01'de yanıt yok | 🔎 | Parametre bayrağı `kdvMatrahina: belirsiz`; iki sonuç farkı gösterilir |
| C-5 | Gümrük kuru: GK md. 30 ve GY md. 57; yükümlülüğün başladığı tarihte yürürlükte TCMB döviz satış kuru | GK md. 30 metni doğrulandı (vergidegundem/KPMG aktarımı; Ticaret Bakanlığı SSS). GY md. 57 numarası Claude tarafından açılmadı | ✅ (GY md. 57 teyidi 🔎) | Gümrük kuru = tescil (yükümlülük) tarihinde yürürlükte TCMB döviz satış kuru. Kaynak ve tarih raporda |
| C-6 | 7846 sayılı CB Kararı kapsamında indirilemeyen KDV, normal ithalat KDV'sinden ayrılmalı | Kapsam metni okunmadı; ikincil kaynakla (Andersen) tutarlı | ✅ | KDV iki satır: "indirilebilir ithalat KDV'si" ve "7846 kapsamında indirimi kabul edilmeyen KDV". Kapsam kullanıcı beyanıyla (evet/hayır/bilmiyorum) |
| C-7 | 2.600.000 TL, altı aylık ithalat toplamına ilişkin bildirim / YMM raporu sınırı; indirim yasağı sınırı değil | Andersen sirkülerindeki anlatımla tutarlı | ⚖️ | Paketteki ifade düzeltilir. Araç bu sınırı hesaba katmaz, yalnız bilgi notu verir: altı aylık toplamı izlemek kullanıcının işidir |
| C-8 | KDVK md. 21'e 2025'te eklenen (ç) bendi | Doğrulandı. 7555 sayılı Kanun (RG 24.07.2025, 32965) ile ÖTV (I) sayılı listedeki malların ithalinde teminata bağlanan ÖTV tutarı KDV matrahına dahil; 55 Seri No.lu KDV GUT değişikliği (04.09.2025) | ✅ | ÖTV (I) listesi kalemlerinde "teminata bağlanan ÖTV" alanı; KDV matrahına eklenir, gümrükte ödenecek ÖTV'ye eklenmez |

## 4. Mimari kararlar (D)

| # | Karar | Durum | Uygulama notu |
|---|---|---|---|
| D-1 | Basit ve profesyonel mod | ✅ | Paket §9 |
| D-2 | Saf hesaplama motoru | ✅ | `hesapla(girdi, parametreler, tarih)` |
| D-3 | Parametreler yürürlük başlangıç ve bitiş tarihleriyle | ✅ | Her parametre: `deger, baslangic, bitis, kaynak, sonKontrol`. Motor hesap tarihine göre geçerli kaydı seçer; boşluk veya çakışma test hatasıdır |
| D-4 | Gümrük kuru, fiilî ödeme kuru ve muhasebe kuru ayrı | ✅ | §5 |
| D-5 | Gümrük kıymeti ve fiilî ticari bedel ayrı | ✅ | §5 |
| D-6 | İGV, EMY, damping, telafi, korunma, maktu vergiler ayrı veri türleri | ✅ | Ortak yapı: `{tur, oran?, maktu?, birim?, paraBirimi?, matrah: 'kiymet'|'miktar', kdvMatrahina, otvMatrahina}` |
| D-7 | Gözetim farkı otomatik olarak mal bedeline eklenmez | ✅ | Paketle uyumlu; yalnız uyarı |
| D-8 | Beyanname bazlı yükler mükerrer hesaplanmadan kalemlere dağıtılır | ✅ | Tek kayıt, dağıtım payları; toplam = kayıt (test) |
| D-9 | ÖTV ve KDV matrahlarından önce dağıtımlar tamamlanır | ✅ | Hesap sırası (§6) |
| D-10 | Farklı para birimlerinde dağıtım ortak para birimine çevrilerek | ✅ | Dağıtım anahtarı TL karşılıklarla hesaplanır (gümrük kuru) |
| D-11 | Farklı ölçü birimleri doğrudan toplanmaz | ✅ (Claude hatası) | Miktar oranında dağıtım yalnız tüm kalemlerin birimi aynıysa açılır; değilse ağırlık veya kıymet zorunlu |
| D-12 | "En büyük kaleme ekleme" ile "en büyük kalan" karıştırılmamalı | ⚖️ (Claude hatası) | **Seçim: en büyük kalan (Hamilton) yöntemi.** Tutarlar kuruşa yuvarlanır; eksik kalan kuruşlar, kesirli kısmı en büyük kalemlerden başlayarak birer kuruş dağıtılır; eşitlikte kalem sırası. Gerekçe: sonuç kalem sırasından ve tek kalemin büyüklüğünden bağımsızdır. Beyannamedeki uygulamayla uyumu 🔎 (paket §15/12) |

## 5. Kur ve bedel modeli (D-4, D-5, D007-17)

| Kavram | Tanım | Kullanıldığı yer |
|---|---|---|
| Gümrük kuru | Yükümlülüğün başladığı (tescil) tarihte yürürlükte TCMB döviz satış kuru (GK md. 30) | Gümrük kıymeti, gümrük vergileri, ÖTV ve KDV matrahı |
| Ödeme kuru | Mal bedelinin fiilen ödendiği gün bankanın uyguladığı kur (kısmi ödemelerde her ödeme için) | Toplam nakit ihtiyacı |
| Muhasebe kuru | Kayıt tarihindeki TCMB döviz alış kuru veya işletmenin politikası; dönem sonu VUK 280 | Stok maliyeti, kur farkı |

**Bedeller:**
- **Gümrük kıymeti:** satış bedeli ± GK md. 27–28 düzeltmeleri; navlun ve sigorta giriş yerine kadar.
- **Ticari bedel:** faturada fiilen ödenen tutar, iskonto ve ödeme planıyla.

Basit modda üç kur varsayılan olarak aynı kabul edilir ve ekranda bu varsayım yazılır.

## 6. Hesap sırası (2.0, D-9 ile)

1. Girdi doğrulama (D007-14/15/16)
2. Kalem bazında ticari bedel (döviz) → gümrük kuru ile TL
3. Navlun ve sigorta dağıtımı (D-10, D-11, D-12) → kalem gümrük kıymeti
4. Kalem bazında GV, İGV/EMY, önlemler (oransal ve maktu)
5. Beyanname bazlı yükler (damga, KKDF tahmini, tescil öncesi giderler) → kalemlere dağıtım (D-8)
6. ÖTV (oransal, maktu, asgari maktu; I sayılı listede teminat tutarı ayrı)
7. KDV matrahı (KDVK 21 a–ç) → KDV; 7846 kapsamı ayrı satır (C-6)
8. Dört sonuç (§7)
9. Birim maliyet (kalem bazında; farklı birimler toplanmaz)

## 7. Dört sonuç ekranı (E) · ⚖️

| # | Sonuç | İçerik | Kapsam notu |
|---|---|---|---|
| 1 | Gümrükte ödenecek | GV + İGV/EMY + önlemler + ÖTV (teminat hariç) + damga + KKDF (kesinleşince) + KDV | — |
| 2 | Toplam nakit ihtiyacı | Ticari bedel (ödeme kuruyla) + navlun + sigorta + 1 + ÖTV teminatı (varsa) + tescil öncesi ve sonrası giderler + giderlerin KDV'si | Teminatın nakit mi banka teminatı mı olduğu kullanıcı seçimi |
| 3 | Muhasebesel stok maliyeti | VUK md. 262 ve 274 çerçevesinde unsur unsur (§13). İndirilemeyen KDV ve seçimlik unsurlar kullanıcının sınıflandırmasına göre (D007-29). **TMS 2 görünümü ayrı sekmede** | §13'teki 🔎 satırlar kesinleşene kadar ilgili unsur "sınıflandırma bekliyor" etiketiyle gösterilir |
| 4 | Ekonomik maliyet | 3 + finansman maliyeti (vade × faiz, kullanıcı girdisi) + akreditif/banka masrafları + ödeme kuru ile gümrük kuru arasındaki fark + diğer ticari giderler | Yönetim bilgisi; vergi veya muhasebe sonucu değildir. Ekranda bu açıklama yer alır |

**Kâr marjı aracına aktarım:** varsayılan 3 (muhasebesel). Kullanıcı 4'ü seçebilir.

## 8. Raporlama ve güvenlik (F)

| # | Bulgu | Karar | Uygulama |
|---|---|---|---|
| F-1 | Excel ve PDF | ✅ | Paket §13 |
| F-2 | Excel formülleri ve JS motoru aynı test vektörleriyle karşılaştırılmalı | ✅ | Test vektörleri JSON olarak tutulur. JS motoru, Python ikizi ve Excel (LibreOffice ile yeniden hesaplanmış) aynı vektörlerde kuruşu kuruşuna eşleşmeli; fark varsa derleme durur |
| F-3 | Faturalar, tedarikçi ve maliyet verileri analitiğe gönderilmez; hassas veri URL'ye yazılmaz | ✅ | Hesap tamamen tarayıcıda yapılır. Metricool ve Cloudflare'e yalnız sayfa görüntüleme gider; form değerleri gönderilmez (olay izleme yok). Paylaşım bağlantısı yalnız kullanıcı isterse ve yalnız tutarsız parametrelerle (mod, para birimi) oluşur. **Mevcut `#cif=` ve kâr marjı aktarımındaki `#maliyet=` tutar taşıyor:** 2.0'da bunun yerini sekme içi `sessionStorage` aktarımı alır; URL'de tutar kalmaz (Navlun sessionStorage tasarımı ile birlikte) |

## 9. Test planı · iki ayrı küme

### 9.1 Regresyon (bugünkü motorun davranışını korur)

Amaç: basit mod, bugünkü girdilerle bugünkü sonuçları verir. Bu küme yalnız "düzeltilmiş olmayan" davranışı doğrular. Mevzuat gereği değişmesi gereken sonuçlar buraya girmez.

| Kod | Senaryo | Beklenen |
|---|---|---|
| R-01 | S1 örnek veri, kur 50,8999 | Vergiler 2.123.865,52 · maliyet 6.251.842,53 · birim 6.251,84 TL |
| R-02 | S2 KDV indirilemez | Maliyet 7.495.211,03 TL |
| R-03 | S3 ÖTV %20, harç 5.000, öncesi 10.000 | Vergiler 3.627.507,72 · maliyet 7.513.211,03 TL |
| R-04 | S4 KDV %10, GV %0, İGV %0 | Vergiler 533.634,55 · maliyet 5.371.345,52 TL |
| R-05 | S5 mal bedeli 0 | Sonuç "–" |
| R-06 | `#cif=` aktarımı, navlun girilmeden | CIF × kur |
| R-07 | Kâr marjı aktarımı | Birim maliyet aktarılır (2.0'da URL yerine sessionStorage) |

**Not:** R-03'te "diğer harç" alanı 2.0'da ayrı türlere bölünecek. Regresyon, bu tutarı "türü belirtilmemiş diğer yük" olarak aynı matrahlara ekleyen geçiş alanıyla çalıştırılır.

### 9.2 Düzeltilmiş davranış (yeni senaryolar)

| Kod | Konu | Beklenen davranış |
|---|---|---|
| N-01 | D007-13 | CIF aktarımında navlun ve sigorta kilitli; kilit açılmadan eklenemez |
| N-02 | D007-14 | Negatif tutar veya oran ya da %100 üstü oran → hata, hesap yok |
| N-03 | D007-15 | "1000abc" → hata |
| N-04 | D007-16 | "1,500" → belirsizlik uyarısı; "1.500,50" → 1500,50; okunan değer gösterilir |
| N-05 | D007-19 | "%0 oran" ile "istisna" raporda ayrı |
| N-06 | D007-20 | Kur tarihi ≠ tescil tarihi → uyarı |
| N-07 | D007-21 | "Örnek" tüm alanları ve seçimleri yükler; önceki seçimler kalmaz |
| N-08 | D007-22 | "Temizle" bütün işlem bilgilerini siler; kur son TCMB kuruna döner |
| N-09 | Çok kalem + kıymet oranında dağıtım | Pay toplamı = navlun; Hamilton ile kuruş farkı yok |
| N-10 | Farklı birimler | Miktar oranında dağıtım seçeneği kapalı |
| N-11 | Farklı para birimleri | Dağıtım TL karşılıklarla; sonuç para birimi sırasından bağımsız |
| N-12 | Damga | Beyanname başına 1.605,80 TL (2026); iki beyanname → 3.211,60 TL; kalemlere dağıtım toplamı korur |
| N-13 | KKDF, kabul kredili, listede değil | "Kesinleşmemiş tahmin" etiketi; toplamlardan ayrı |
| N-14 | KKDF, 2015/7511 listesinde | %0 |
| N-15 | KKDF, kısmi peşin/kısmi vadeli | Yalnız vadeli kısım için tahmin |
| N-16 | ÖTV (I), teminat | Teminat KDV matrahına girer, gümrükte ödenecek ÖTV'ye girmez (KDVK 21/ç) |
| N-17 | 7846 kapsamı "evet" (D007-29) | KDV "indirimi kabul edilmeyen KDV" satırında. Sınıflandırma seçilmeden stok maliyeti sonucu "seçim bekliyor" gösterir. "VUK: maliyet" seçilirse stoğa, "VUK: gider" seçilirse dönem giderine yazılır. TMS 2 görünümünde her iki durumda stok maliyetinde; fark satırı gösterilir |
| N-18a | Karma vergi (`toplam`) | Oransal + maktu × miktar |
| N-18b | Hangisi yüksekse / asgari maktu (`buyuk`) | max(oransal, maktu × miktar); hangisinin uygulandığı raporda |
| N-18c | Azami tavan (`azami`) | min(oransal, tavan × miktar) |
| N-18d | Birleşim türü eksik | Hesap yapılmaz, "tarife hükmü seçilmeli" hatası |
| N-19 | Dört sonuç mutabakatı (D007-31) | Nakit (2) − stok maliyeti (3) = indirilebilir KDV + gider yazılanlar + ödeme/muhasebe kuru farkı + teminat + finansman; kalan ≤ 0,01 TL. Ödeme kuru > muhasebe kuru ve < muhasebe kuru vakaları ayrı test edilir (eşitsizlik varsayılmaz). 4 = 3 + ekonomik ekler |
| N-20 | Parametre tarihi | 31.12.2026 ve 01.01.2027 tarihli hesaplarda doğru damga kaydı seçilir; boşluk → hata |
| N-21 | Güvenlik | Hesap sırasında ağ isteği yok (analitik dahil); URL'de tutar yok |

Her senaryo JS motoru, Python ikizi ve (F-2) Excel'de aynı sonucu vermeli.

## 10. Açık mevzuat ve uygulama başlıkları · ana liste (hiçbiri kapatılmadan silinmez)

Durum: 🔎 açık · 🟡 kısmen (ikincil kaynakla, resmî metin bekleniyor) · ✅ kapandı (kaynakla).

| # | Konu | Durum | Gelinen nokta / kaynak | Sonraki adım (sorumlu) |
|---|---|---|---|---|
| 🔎-1 | Vesaik mukabili ödemede KKDF (C-2; Genelge 2009/110, güncel uygulama) | 🔎 | Genelge metni okunmadı | Bakanlık belgesi + güncel özelge (ChatGPT) |
| 🔎-2a | KKDF'nin KDV matrahına girişi | 🟡 | 7846 özelgesi KKDF'yi KDV matrahına dâhil unsurlar arasında sayıyor (§12.1) | Resmî özelge metni (ChatGPT) |
| 🔎-2b | KKDF matrahı (fatura bedeli, CIF), kur türü ve tarihi | 🔎 | KKDF 6 Sıra No.lu Tebliğ md. 2; GS043 tam metin okunmadı | 88/12944 ve tebliğler resmî metin (ChatGPT) |
| 🔎-2c | Peşin ödemede KKDF tevsiki | 🟡 | Yükümlülük başlamadan transfer + tevsik → KKDF yok (GİB özelgeleri) | N-15'e tevsik bayrağı (Claude) |
| 🔎-2d | 2015/7511 BKK listesinin güncel GTİP karşılığı | 🔎 | Liste karar tarihindeki GTİP'lere göre; sonraki tarife değişikliklerinde eşleme sorusu var (muhasebetr özelge özeti) | Güncel GİB/Bakanlık görüşü (ChatGPT) |
| 🔎-3 | Damga vergisinin KDV matrahına girişi | ✅ | KDVK 21/b; GİB özelgesi 11.11.2016 (§12.1) | — |
| 🔎-3a | Damga vergisi pişmanlık zammının KDV matrahına girişi | 🔎 | Uygulamada tartışmalı (§12.1) | Araç kapsamı dışı; yalnız not |
| 🔎-4 | GY md. 57 (kur) | 🔎 | Kur hükmünün yönetmelikteki yeri teyit edilemedi; GK md. 30 yeterli | Resmî metin (düşük öncelik) |
| 🔎-5 | Beyannamede kalem bazında yuvarlama ve navlun dağıtım uygulaması (D-12) | 🔎 | — | BİLGE uygulaması; gümrük müşaviri gözlemi (Serdar Bey) |
| 🔎-6 | VUK – TMS 2 maliyet unsurları | 🟡 | §13 tablosu; 🔎 satırlar orada | ChatGPT denetimi |
| 🔎-7 | 7846 kapsamı | 🟡 | Kapsam ve 2.600.000 TL bildirim/rapor sınırı doğrulandı (§12.1) | — |
| 🔎-7a | İGV'nin tek başına 7846 kapsamına girip girmediği | 🔎 | Yalnız korunma önlemi niteliğindeyse | Özelge taraması (ChatGPT) |
| 🔎-7b | 2.600.000 TL için "ithalat bedeli" tanımı (toplam mı, kapsamdaki mi) | 🔎 | Tebliğde tanım yok, görüş ayrılığı var (EY) | Bilgi notu; araç hesaplamaz |
| 🔎-8 | Damga vergisinin beyanname sayısı ve kalemlere dağıtımı (C-4) | 🟡 | 2026: 1.605,80 TL/beyanname; tablo yeri ikincil kaynakla | DVK (1) sayılı tablo resmî metin (ChatGPT) |
| 🔎-9 | ÖTV (I) teminatı (KDVK 21/ç) uygulama ayrıntısı: teminatın çözülmesi ve muhasebesi | 🔎 | Matraha giriş doğrulandı (7555) | 55 Seri KDV GUT değişikliği metni (ChatGPT) |
| 🔎-10 | Maktu/oransal birleşim türlerinin tarife cetvelindeki gösterimi (D007-30) | 🔎 | Karma, asgari ve tavan örnekleri tarife satırından okunmalı | Gümrük Tarife Cetveli örnekleri (ChatGPT) |
| 🔎-11 | Kur farkı, KKDF, akreditif/banka masrafı ve depolamanın VUK'taki yeri (§13 🔎 satırları) | 🔎 | §13 | Özelge taraması (ChatGPT) |
| ⏳ | R02 denetimi D007-23…28'deki mevzuat başlıkları | ⏳ | R02 metni bekleniyor | Serdar Bey / ChatGPT metni iletir |

## 11. Uygulama sırası (onaydan sonra) · R03'e göre yeniden sıralandı

0. **Hazırlık (yapıldı, canlıya dokunmadan):** test vektörleri, Python ikizi, regresyon testi, sayı biçimi testleri (`taslak/ithalat-2.0-regresyon` dalı).
1. **İlk geliştirme aşaması · URL'deki hassas verilerin kaldırılması (N-21, F-3).** Motordan bağımsız, düşük riskli ve hemen yararlı olduğu için öne alındı. Kapsam §14.2'deki üç aktarım zinciri:
   - kıymet → ithalat (`#cif`),
   - ithalat → kâr marjı (`#maliyet`),
   - çeki listesi → taşıma (`#kg`, `#m3`).
   Aktarım sekme içi `sessionStorage` ile yapılır ve alındığı anda silinir. Eski bağlantılar bir geçiş süresi boyunca okunur, okunduktan sonra adres satırından temizlenir (`history.replaceState`).
   R-06 ve R-07 yeni aktarımla yeniden yazılır. Kullanıcı onayıyla küçük bir yayın olarak çıkar.
2. 🔎 başlıkların kapanması (ChatGPT) ve R02 bulgularının (D007-23…28) işlenmesi.
3. Serdar Bey onayı: kapsam, dört sonuç, modlar, KKDF gösterimi, sınıflandırma seçimleri (§13).
4. Motorun ayrılması; R-01…R-05 yeşil olmalı. Canlı davranış değişmez.
5. Ortak sayı ayrıştırıcı (D007-15/16, §15). Bu adım bütün araçları etkiler (§14.1); ayrı yayın olur, 52 aracın regresyonuyla birlikte.
6. D007-13…22 düzeltmeleri (N-01…N-08); küçük yayın, kullanıcı onayıyla.
7. Parametre dosyası (tarihli) + damga + KKDF tahmini + 7846 satırı + KDVK 21/ç (N-12…N-17, N-20).
8. Profesyonel mod: kalem tablosu, çoklu döviz, dağıtım, maktu birleşim türleri ve önlemler (N-09…N-11, N-18a–d).
9. Dört sonuç + mutabakat + Excel/PDF + test vektörü karşılaştırması (N-19, F-2).

Her adım ayrı dalda yapılır. Önce yerel test yapılır, sonra kullanıcı onayı alınır ve yayımlanır; değişiklik geçmişine işlenir.

## 12. Ek: 06.12.2026 gece çalışması (Serdar Bey "kaldığımız yerden devam" talimatı)

### 12.1 Açık araştırmalarda ilerleme (Claude ön araştırması; ChatGPT denetimine)

| # | Konu | Bulgu | Kaynak (ikincil, resmî metinle teyit edilecek) | Yeni durum |
|---|---|---|---|---|
| 🔎-3 | Damga vergisinin KDV matrahına girişi | İthalat sırasında ödenen damga vergisi KDVK 21/b kapsamında ithalat KDV matrahına dahil. Gümrük idareleri de bunu kontrol ediyor; pişmanlık zammının dahil olup olmadığı ise tartışmalı | GİB özelgesi 11.11.2016, 39044742-010-203918 (menşe şahadetnamesi damga vergisi); DV İç Genelgesi 2013/1'e atıf (Ekonomi Gazetesi); KDV GUT "her türlü vergi, resim, harç ve paylar" | 🔎 → **✅ dahil** (parametre `kdvMatrahina: true`). Pişmanlık zammı kapsam dışı |
| 🔎-2a | KKDF'nin KDV matrahına girişi | 7846 özelgesinde KKDF, damga ve gümrük vergisiyle birlikte "KDV matrahına dâhil" tutarlar arasında sayılıyor. KDV GUT'taki "destekleme ve fiyat istikrar fonu … katılma payları gibi ödemeler" ifadesiyle de tutarlı | GİB özelgesi (alomaliye, 16.02.2026); KDV GUT ithalatta matrah | **✅ dahil** (resmî özelge metni ChatGPT teyidine) |
| 🔎-2b | KKDF matrahı (fatura bedeli mi, CIF mi) ve kur | Netleşmedi. KPMG/vergidegundem GS043 dövizli faturanın TL ödenmesi hâlinde kıymet, KDV matrahı ve KKDF tereddüdünü ele alıyor; tam metin okunmadı | KKDF 6 Sıra No.lu Tebliğ md. 2; 2017/20 Genelge (GS043 içinde) | 🔎 kalır; KKDF yalnız "kesinleşmemiş tahmin" olarak gösterilir (C-3) |
| 🔎-2c | Peşin ödemede KKDF | Mal bedeli gümrük yükümlülüğünün başladığı tarihten önce transfer edilmiş ve bu, transfer bildirim formu veya banka yazısıyla tevsik edilmişse KKDF doğmuyor; tevsik edilemeyen tutar kesintiye tabi | GİB özelgeleri (Lexpera 70903105-165-01-02-E-97610); muhasebetr | Paketle uyumlu; N-15'e "tevsik" bayrağı eklenir |
| 🔎-7 | 7846 kapsamı | RG 24.11.2023, 32379. Kapsam: gözetim uygulaması (gözetim kıymeti farkı) ile korunma önlemi ve haksız rekabet önlemleri nedeniyle ödenen tutarlar, bunlara bağlı vergi, resim, harç ve paylar ve bunlardan doğan KDV. 2.600.000 TL, 57 Seri No.lu KDV GUT ve KDV Sirküleri/71'deki bildirim veya Özel Amaçlı YMM Raporu sınırı (C-7 doğrulandı). "İthalat bedeli"nin toplam ithalat mı yoksa yalnız kapsamdaki ithalat mı olduğu tartışmalı | EY, Andersen, alomaliye (KDV Sirküleri/71, 27.07.2026) | Kapsam ✅; ilave gümrük vergisinin (İGV) tek başına kapsama girip girmediği 🔎 (yalnız korunma önlemi niteliğindeyse) |
| 🔎-4 | GY md. 57 | Gümrük Yönetmeliği'nin kıymet kısmı md. 43–57; kur hükmünün yönetmelikteki yeri teyit edilemedi. Kanun hükmü (GK md. 30) yeterli | — | 🔎 kalır, düşük öncelik |

### 12.2 Regresyon altyapısı (§11 adım 0; canlı motora dokunulmadı)

Dal: `taslak/ithalat-2.0-regresyon` (ana dala alınmadı). Canlı sayfa ve motor değişmedi.

| Dosya | İşlev |
|---|---|
| `araclar/ithalat_vektorler.json` | Ortak test vektörleri: `regresyon` R-01…R-05 (korunacak davranış) ve `bilinen_hatali` H-15, H-16a–e (bugünkü davranış belgelenir, kilitlenmez; 2.0'da değişecek) |
| `araclar/ithalat_ikiz.py` | Bugünkü motorun Python ikizi. Sayfadaki JS ile satır satır aynı formüller ve `HM.sayi` taklidi. Vektörleri bağımsız hesaplar |
| `araclar/ithalat_regresyon.js` | Aynı vektörleri yerel sitedeki araca girer (R-01…R-07); `#cif` aktarımı ve kâr marjı bağlantısı dahil |

**Sonuç (06.12.2026):**
- Python ikizi: R-01…R-05 ve H-15/16 vektörlerinin tamamı tamam.
- Playwright: R-01…R-07'nin tamamı tamam.
- Gece boyunca site derlemesinde izlenen dosyalarda değişiklik olmadı.

F-2 (JS = Python = Excel) için Excel ayağı, 2.0 motoru yazılırken eklenecek.

## 13. VUK md. 262 ve 274 ile TMS 2 maliyet unsurları karşılaştırması (R03 iş 1; 🔎-6)

**Dayanaklar:**
- **VUK md. 274:** emtia maliyet bedeliyle değerlenir.
- **VUK md. 262, temel tanım:** maliyet bedeli, iktisadi bir kıymetin iktisap edilmesi veya değerinin artırılması münasebetiyle yapılan ödemelerle bunlara müteferri bütün giderlerin toplamıdır.
- **VUK md. 262, 7338 sayılı Kanunla (RG 26.10.2021) eklenen unsurlar:**
  - (a) doğrudan ilgili gümrük vergileri, gümrük komisyonları, yükleme, boşaltma, nakliye ve montaj giderleri;
  - (b) doğrudan ilgili resim ve harçlar, noter, danışmanlık, komisyon ve benzeri giderler;
  - (c) finansmanda kullanılan kredilerin faiz ve kur farkları, emtiada stoklara giriş tarihine kadar.
  Kaynak: GİB özelgesi E-11395140-105[VUK3-285]-1446233 içindeki madde metni (Lexpera). Resmî Gazete metniyle teyit edilecek.
- **KDVK md. 58:** indirilebilecek KDV gider yazılamaz. İndirilemeyen KDV, GİB görüşlerine göre işin mahiyetine göre gider veya maliyet unsurudur.
- **TMS 2:**
  - par. 10–11: satın alma maliyeti; ithalat vergileri ve sonradan geri alınamayan diğer vergiler, taşıma, yükleme-boşaltma ve doğrudan ilişkilendirilebilen giderler dahil, ticari iskontolar düşülür.
  - par. 16: maliyete girmeyenler (üretim gerektirmedikçe depolama, genel yönetim, satış giderleri).
  - par. 18: vadeli alımda finansman unsuru faiz gideridir.
- **TMS 21:** yabancı para borçlarının kur farkları kâr veya zarara yazılır.

| # | Unsur | VUK (262/274) | TMS 2 | Araçta 2.0 davranışı | Durum |
|---|---|---|---|---|---|
| M-1 | Mal bedeli (ticari iskontolar düşülmüş) | Maliyet | Maliyet (par. 11) | Stok maliyeti | ✅ |
| M-2 | Navlun ve sigorta (giriş yerine kadar) | Maliyet (262/a nakliye) | Maliyet (par. 11) | Stok maliyeti | ✅ |
| M-3 | GV, İGV, EMY, damping, telafi, korunma vergileri | Maliyet (262/a gümrük vergileri) | Maliyet (geri alınamayan ithalat vergileri) | Stok maliyeti | ✅ |
| M-4 | Gümrük müşaviri komisyonu, tescil öncesi ardiye, antrepo, liman | Maliyet (262/a gümrük komisyonları; 262/b komisyon) | Maliyet (doğrudan ilişkilendirilebilir) | Stok maliyeti | ✅ |
| M-5 | Damga vergisi (beyanname) | 🟡 Maliyet görüşü ağır basıyor (doğrudan ilgili vergi). 262/b "resim ve harçlar" lafzı damga vergisini açıkça saymıyor | Maliyet (geri alınamayan vergi) | Varsayılan stok maliyeti, kaynak notuyla | 🟡 |
| M-6 | ÖTV, indirilemeyen kısım | Maliyet | Maliyet (geri alınamayan) | Stok maliyeti | ✅ |
| M-6a | ÖTV, ileride indirilecek veya iade alınacak kısım; (I) listesinde teminat (KDVK 21/ç) | Maliyete girmez (alacak veya teminat) | Girmez (geri alınabilen) | Ayrı satır; nakitte görünür | 🔎-9 |
| M-7 | İndirilebilir ithalat KDV'si | Girmez (KDVK 58) | Girmez | Nakitte görünür, stokta yok | ✅ |
| M-8 | İndirilemeyen KDV (7846, KDVK 30) | **Maliyet veya gider** (işin mahiyetine göre; GİB) | Maliyet (geri alınamayan vergi) | **Kullanıcı seçer (D007-29);** iki görünüm arasındaki fark satırı | ✅ seçim |
| M-9 | KKDF | 🔎 İthalata bağlı fon olarak maliyet görüşü ile vadeli ithalatın finansman maliyeti olarak gider görüşü birlikte var | 🔎 Geri alınamayan ithalat yükü (maliyet) mi, finansman unsuru (par. 18, gider) mi | "Sınıflandırma bekliyor" etiketi; seçimle | 🔎-11 |
| M-10 | Kur farkı, stoklara girişe kadar (kredi kaynaklı) | Maliyet (262/c) | Kâr veya zarar (TMS 21) | VUK'ta stok, TMS 2'de dönem; fark satırı | 🟡 |
| M-10a | Kur farkı, satıcıya olan döviz borcundan (kredi değil) | 🔎 262/c lafzı "kredilere ait"; 7338 öncesi GİB görüşü stoktaki emtiaya ilişkin kur farkının gider veya maliyet yazılabileceği yönünde (2012 özelgesi) | Kâr veya zarar | Seçimle; varsayılan yok | 🔎-11 |
| M-11 | Kur farkı ve faiz, stoklara girişten sonra | Gider (262/c sınırı) | Kâr veya zarar | Dönem gideri; ekonomik maliyette (4) görünür | 🟡 |
| M-12 | Vade farkı / finansman faizi | Stoklara girişe kadar maliyet (262/c), sonrası gider | Faiz gideri (par. 18) | VUK–TMS fark satırı | 🟡 |
| M-13 | Akreditif açılış, teyit ve banka komisyonları | 🟡 Komisyon niteliğindekiler maliyet (262/b); faiz ve iskonto niteliğindekiler gider | Doğrudan işlem maliyeti → maliyet; finansman niteliği → gider | Masraf türüne göre iki ayrı alan | 🔎-11 |
| M-14 | Gümrükleme sonrası depoya nakliye | Maliyet (262/a nakliye) | Maliyet (mevcut konuma getirme) | Stok maliyeti | ✅ |
| M-15 | Tescil sonrası depolama | 🔎 | Gider (par. 16/b, üretim gerektirmedikçe) | Varsayılan dönem gideri; seçimle | 🔎-11 |
| M-16 | Gözetim kıymeti farkı (D-7) | Ödenmiş bedel değil; yalnız vergilerin matrahını büyütür | Aynı | Uyarı; mal bedeline eklenmez | ✅ |

**Sonuç:**
- Stok maliyeti tek bir sayı değil; VUK ve TMS 2 görünümleri ayrı hesaplanır.
- 🔎 ve "seçim" satırları için araç varsayım yapmaz, seçimi raporda yazar.
- N-17 ve N-19 bu tabloya göre yeniden yazıldı (§9.2).

## 14. Ortak `HM.sayi` ve URL aktarım envanteri (R03 iş 2 ve 6)

### 14.1 Sayı okuma envanteri (`kaynak/hesap/`, 06.12.2026, depodaki kaynak)

| Grup | Araç sayısı | Ayrıntı |
|---|---|---|
| Ortak `HM.sayi` kullanan | **52** | Kaynak klasöründeki 57 dosyadan sayısal girdi alan araçların tamamı. `_ortak.js`, `_ortak.css`, `index.html`, `incoterms.html` ve `cvoa.html` sayısal girdi okumuyor |
| `HM.sayi` dışında ayrıştırma | 2 | `is-kurma-maliyeti`: TR dışındaki dillerde `parseFloat(s.replace(/,/g,''))`. Arap ve Fars rakamları okunamaz ve sessizce 0 sayılır. `kur-farki` ve `is-kurma-maliyeti`: `kurlar.json` okuması (makine verisi, kullanıcı girdisi değil) |
| `type="number"` alan | 0 | Tüm sayısal alanlar `inputmode="decimal"` metin alanı |
| Çok dilli araç | 1 | `is-kurma-maliyeti` (#dil=tr/en/ar/fa). EN/AR/FA site sayfalarında hesaplama aracı yok |
| Yüksek etkili kullanım | — | `ithalat` (11 alan), `ihracat-belgeleri` (14 çağrı, belge tutarları), `konteyner` (7), `cek-senet-iskonto` (6), `tasima` (6), `tapu-harci` (5) |

**Sonuçlar:**
- Ortak ayrıştırıcıdaki her değişiklik 52 aracı etkiler. Bu yüzden ayrı yayın olarak ele alınır ve 52 aracın örnek veri dökümüyle (`araclar/hesap_testleri.js`) önce ve sonra karşılaştırılır (§11 adım 5).
- Okunamayan değerin sessizce 0 sayılması `ithalat` (`z()`) ve `is-kurma-maliyeti` araçlarında görüldü.
- Diğer 50 aracın NaN durumunda ne yaptığı araç araç çıkarılacak. Bu, sonraki envanter adımı.

### 14.2 URL'de tutar taşıyan aktarımlar (N-21, F-3)

| Zincir | Parametre | İçerik | Not |
|---|---|---|---|
| kıymet → ithalat | `#cif=…&pb=…` | CIF tutarı | |
| ithalat → kâr marjı | `#maliyet=…&pb=TL` | Birim maliyet | |
| çeki listesi → taşıma | `#kg=…&m3=…` | Sevkiyat ağırlığı ve hacmi | |
| ihracat belgeleri | `#proforma`, `#commercial` | Yalnız belge türü | Tutar yok, kapsam dışı |
| iş kurma maliyeti | `#dil=…` | Yalnız dil | Kapsam dışı |
| incoterms, hesaplama merkezi | Kural kodu, kategori | Tutar yok | Kapsam dışı |

`#` sonrası kısım sunucuya gönderilmez. Ancak tarayıcı geçmişinde, kopyalanan ve paylaşılan bağlantılarda, ekran görüntülerinde ve sayfadaki betiklerin okuyabildiği `location` nesnesinde kalır. §11 adım 1 bu üç zinciri kapsar.

## 15. TR/EN/AR/FA sayı biçimi testleri (R03 iş 3)

**Dosyalar** (`taslak/ithalat-2.0-regresyon` dalı):
- `araclar/sayi_bicim_vektorleri.json`: 25 vektör (TR 13, EN 5, AR 4, FA 3).
- `araclar/sayi_bicim_testi.js`: ortak `HM.sayi`'yi değiştirmeden ölçer.

**Bugünkü sonuç:** 25 vektörün 9'u doğru, 16'sı yanlış.

| Dil | Girdi | Kasıt | Bugün `HM.sayi` | 2.0 beklenen |
|---|---|---|---|---|
| tr | `1.500` · `1.500,50` · `1500,5` · `1 500,50` · `0,5` · `1.500.000` · `1,500` | doğru değerler | doğru | aynı |
| tr | `1.5` | belirsiz | 1,5 | belirsiz → onay |
| tr | `1.50.0` | hatalı | **1,5** (sessiz) | hata |
| tr | `1000abc` | hatalı | **1000** (sessiz) | hata |
| tr | `-1.000` | −1000 | −1000 | tutar alanında hata |
| tr | `%18` · `₺1.250,00` | 18 · 1250 | okunamadı | kabul (simge atılır) |
| en | `1,500` | 1500 | **1,5** | 1500 (EN modunda) |
| en | `1,500.50` | 1500,5 | **1,5005** (sessiz, en tehlikeli) | 1500,5 |
| en | `1.500` | belirsiz | 1500 | belirsiz → onay |
| en | `$1,250.00` | 1250 | okunamadı | 1250 |
| ar | `١٬٥٠٠٫٥٠` · `١٥٠٠` | 1500,5 · 1500 | okunamadı → araçta 0 | Arap-Hint rakamları ve U+066B/U+066C ayırıcıları desteklenir |
| ar | `1,500.50` | 1500,5 | **1,5005** | 1500,5 |
| ar | `١٥٠٠,٥` | karışık | okunamadı | belirsiz → onay |
| fa | `۱٬۵۰۰٫۵۰` · `۱۵۰۰` | 1500,5 · 1500 | okunamadı → araçta 0 | Fars rakamları desteklenir |
| fa | `۱,۵۰۰` | karışık | okunamadı | belirsiz → onay |

**2.0 ayrıştırıcı ilkeleri:**
- Biçim, sayfanın diline göre belirlenir.
- Rakamlar önce normalleştirilir: Arap-Hint ve Fars rakamları Latin rakama çevrilir.
- Belirsiz girişte sistem tahmin yapmaz, kullanıcıya sorar.
- Artık karakter hatadır; para simgesi ve yüzde işareti ise kabul edilir.
- Okunan değer alanın altında gösterilir.
- Okunamayan değer asla 0 sayılmaz.

Bu vektörler 2.0 ayrıştırıcısının kabul testi olur.

## 16. R03 değişiklik özeti (06.12.2026)

| # | R03 talebi | Yapılan | Yer |
|---|---|---|---|
| 0 | R02 düzeltmelerini (D007-23…28) birleştir | **Yapılamadı: R02 metni Claude'a ulaşmadı.** Yer tutucular açıldı (⏳). Metin gelince işlenecek | §2, §10 |
| — | D007-29 | ✅ İndirilemeyen KDV için sınıflandırma seçimi ve iki görünüm; N-17 yeniden yazıldı | §2, §7, §9.2, §13 M-8 |
| — | D007-30 | ✅ Birleşim türleri (`toplam`/`buyuk`/`azami`); N-18 dört teste ayrıldı; 🔎-10 eklendi | §2, §9.2, §10 |
| — | D007-31 | ✅ Eşitsizlik kaldırıldı, mutabakat testi kondu; ödeme kuru hem büyük hem küçük senaryolarla | §2, §9.2 |
| 1 | VUK–TMS 2 tablosu | ✅ 17 unsur; 6'sı 🟡 veya 🔎 | §13 |
| 2 | HM.sayi envanteri | ✅ 52 araç; 2 farklı ayrıştırma yolu; sessiz 0 riski | §14.1 |
| 3 | TR/EN/AR/FA testleri | ✅ 25 vektör; bugün 9 doğru, 16 yanlış | §15 |
| 4 | D007-13…31 tek tablo | ✅ (23…28 ⏳) | §2 |
| 5 | Açık mevzuat başlıkları | ✅ 18 başlıklık ana liste; yeni başlıklar: 🔎-2d, 3a, 7a, 7b, 8, 9, 10, 11 | §10 |
| 6 | URL'deki verilerin kaldırılması ilk aşamaya | ✅ §11 adım 1; üç zincir | §11, §14.2 |

Canlı hesap motoru, ortak `HM.sayi` ve site sayfaları değişmedi.
