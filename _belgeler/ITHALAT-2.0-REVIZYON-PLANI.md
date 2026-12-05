# SNS İthalat Maliyeti 2.0 · Revizyon planı (SNS-D003 + SNS-D007-R01 yanıtı)

> Hazırlayan: Claude · 06.12.2026 · Dayanak: ChatGPT "SNS-D003 + SNS-D007-R01 – Bağımsız Denetim Bulguları" (06.12.2026) ve `17-SNS-ITHALAT-2.0-DENETIM-PAKETI.md`
> Durum: **Plan. Canlı hesap motorunda değişiklik yok.** Açık mevzuat denetimleri tamamlanıp Serdar Bey onayı alınmadan motora müdahale edilmeyecek.
> İşaretler: ✅ **Kabul** · ⚖️ **Kabul, kapsam notuyla** · ❌ **İtiraz** · 🔎 **Açık araştırma**

## 0. Özet

| Grup | Bulgu | ✅ | ⚖️ | ❌ | 🔎 |
|---|---|---|---|---|---|
| A. Matematik | 1 | 1 | – | – | – |
| B. Kod (D007-13…22) | 10 | 8 | 2 | – | – |
| C. Mevzuat | 8 | 5 | 1 | – | 2 |
| D. Mimari | 12 | 11 | 1 | – | – |
| E. Dört sonuç ekranı | 1 | – | 1 | – | – |
| F. Raporlama ve güvenlik | 3 | 3 | – | – | – |

İtiraz edilen bulgu yok. ChatGPT'nin iki düzeltmesi Claude'un paketteki kendi hatalarını kapatıyor:
- "En büyük kaleme ekleme" ile "en büyük kalan" yöntemi karıştırılmıştı (D-12).
- Miktar oranında dağıtımda farklı birimler toplanıyordu (D-11).

## 1. Matematik denetimi (A)

| # | Bulgu | Karar | Not |
|---|---|---|---|
| A-1 | S1–S4 kuruşu kuruşuna doğru; S5 sınır kontrolü kodda var | ✅ | Claude 06.12.2026'da S1'i yerel kopyada yeniden çalıştırdı. Sonuç değişmedi: vergiler 2.123.865,52 TL, maliyet 6.251.842,53 TL, birim maliyet 6.251,84 TL. Aritmetik onayı mevzuat onayı değildir |

## 2. Kod bulguları (B) · yerel testle doğrulama

**Test yöntemi:**
- Testler mevcut aracın depodaki kopyasında, `localhost`'ta çalıştırıldı (Playwright, 06.12.2026). Canlı site kullanılmadı.
- Betik: `araclar/ithalat_d007_bulgu_testi.js`. Bu betik araçta değişiklik yapmaz, yalnız ölçer.
- Ortak girdi: kur 50,0000; mal bedeli 1.000; diğer alanlar 0.

| # | Bulgu | Test | Gözlenen (bugünkü davranış) | Karar | 2.0 çözümü |
|---|---|---|---|---|---|
| D007-13 | CIF aktarımından sonra navlun ve sigortanın tekrar eklenmesi | `#cif=1000` ile gel, navlun 100 gir | Aktarım notu görünüyor, ancak maliyet **55.000 TL** (beklenen 50.000 TL). Navlun ikinci kez eklendi | ✅ | CIF aktarımında navlun ve sigorta alanları kilitlenir ve "CIF'e dahil" yazar; kilidi açmak için açık onay istenir. Motor `kiymetTuru: 'CIF'` bilgisini taşır |
| D007-14 | Negatif girdiler motorda engellenmiyor | Mal bedeli −1.000; gider −5.000 | Negatif mal bedelinde sonuç "–" (toplam > 0 kontrolü yakalıyor). **Negatif gider kabul edildi:** maliyet 50.000 → 45.000 TL | ⚖️ kısmen doğrulandı | Motor seviyesinde doğrulama: tutar ve oranlar ≥ 0 ve oran ≤ 100 (maktu hariç). Hatalı alan işaretlenir, hesap yapılmaz |
| D007-15 | `parseFloat` kısmen geçersiz sayıyı kabul ediyor | "1000abc" | **50.000 TL** hesaplandı | ✅ | Katı sayı ayrıştırıcı: yalnız tam eşleşen biçimler kabul edilir; "abc" artığı hata |
| D007-16 | Türkçe ve İngilizce sayı biçimleri karışıyor | "1.500", "1.5", "1,500", "1500.50", "1.500,50" | Sırasıyla 1.500 · 1,5 · 1,5 · 1.500,50 · 1.500,50 olarak okundu. "1,500" İngilizce okuyucu için 1.500'dür, araç 1,5 aldı | ✅ | Biçim kuralı tek ve görünür: Türkçe (binlik nokta, ondalık virgül). Belirsiz girişte ("1,500", "1.5") onay sorulur. EN/AR/FA sürümlerde yerel biçim. Alan altında okunan değer gösterilir ("1.500,00 olarak okundu") |
| D007-17 | Gümrük kıymeti ile fiilî ödeme bedeli aynı kabul ediliyor | Kod incelemesi | Toplam maliyet, gümrük kuruyla TL'ye çevrilen CIF'ten başlıyor; mal bedelinin fiilen ödendiği kur ve tutar ayrı değil | ✅ | §5: gümrük kıymeti (vergi matrahı) ile ticari bedel (nakit ve muhasebe) ayrı tutulur; üç kur türü |
| D007-18 | Farklı vergi türleri tek harç alanında | Kod incelemesi | Damga, KKDF, EMY, damping ve maktu ÖTV aynı "diğer" alanına giriyor; KDV ve ÖTV matrahına toplu ekleniyor | ✅ | Her yük ayrı veri türü (§5, D-6); matraha girişi tek tek parametreyle belirlenir |
| D007-19 | Sıfır KDV oranı ile istisna ayrışmıyor | KDV seçenekleri | Tek seçenek: "%0 / istisna" | ✅ | Ayrı seçenekler: "%0 oran" ve "istisna (dayanak seçilir)". Raporda dayanak yazılır. Sonuç tutarı aynı olsa da raporlama ve indirim hakkı açısından ayrışır |
| D007-20 | Kur geçerlilik tarihi kontrolü yok | Sayfa metni | Kur tarihi yalnız üst kur bandında (04.12.2026). Kur alanında tarih yok; tescil tarihiyle karşılaştırma yok | ✅ | Kur alanının altında "TCMB · gg.aa.yyyy" gösterilir. Profesyonel modda tescil tarihi girilir. Kur tarihi ile tescil tarihi uyuşmazsa uyarı verilir (GK md. 30) |
| D007-21 | Örnek düğmesi tüm tercihleri sıfırlamıyor | KDV %10, KDV indirilemez, EUR, kur 99, GTİP 8501 seçildi; "Örnek"e basıldı | KDV **10**, indirim **indirilemez**, para birimi **EUR**, kur **99,0000**, GTİP **8501** kaldı. Örnek veri farklı tercihlerle hesaplandı | ✅ | "Örnek" tam bir senaryo yükler: bütün alanlar ve seçimler, kur da elle girilmiş sayılmadan |
| D007-22 | Temizle düğmesi tüm işlem bilgilerini temizlemiyor | Örnek yüklendi, GTİP 8501 girildi, "Temizle"ye basıldı | Tanım, GTİP, menşe, birim, kur, KDV oranı ve indirim seçimi kaldı; yalnız tutarlar silindi | ⚖️ | Temizle: işlem bilgileri ve tutarlar silinir, seçimler varsayılana döner. **Kur korunur, ancak "son TCMB kuru"na geri döner.** Gerekçe: kullanıcının elle girdiği kurun ikinci hesaba taşınması da bir hata kaynağıdır |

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
| 3 | Muhasebesel stok maliyeti | VUK md. 262 ve 274 (maliyet bedeli) çerçevesinde: kıymet + gümrük vergileri + ÖTV (indirilemiyorsa) + tescile kadar giderler + indirilemeyen KDV. **TFRS (TMS 2) görünümü ayrı sekmede** | Kur farkları, KKDF ve finansman giderlerinin VUK ve TMS 2'deki farklı ele alınışı 🔎. İkisi arasındaki farklar satır satır gösterilir |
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
| N-17 | 7846 kapsamı "evet" | KDV indirilemez satırında; stok maliyetine eklenir |
| N-18 | Maktu GV + oransal GV | İkisi toplanır; maktu birim × miktar |
| N-19 | Dört sonuç tutarlılığı | 3 ≤ 2 (indirilebilir KDV düşülünce); 4 = 3 + ekonomik ekler |
| N-20 | Parametre tarihi | 31.12.2026 ve 01.01.2027 tarihli hesaplarda doğru damga kaydı seçilir; boşluk → hata |
| N-21 | Güvenlik | Hesap sırasında ağ isteği yok (analitik dahil); URL'de tutar yok |

Her senaryo JS motoru, Python ikizi ve (F-2) Excel'de aynı sonucu vermeli.

## 10. Açık araştırmalar (uygulama öncesi kapanmalı)

| # | Konu | Önerilen yol |
|---|---|---|
| 🔎-1 | Vesaik mukabili ve KKDF (C-2; Genelge 2009/110, güncel uygulama) | ChatGPT: Ticaret Bakanlığı belgesi + güncel GİB/Bakanlık özelgesi |
| 🔎-2 | KKDF matrahı (fatura bedeli mi, CIF mi), kur türü ve tarihi; KDV matrahına girişi | 88/12944 sayılı Karar ve KKDF tebliğleri, resmî metin |
| 🔎-3 | Damga vergisinin KDV matrahına girişi | KDVK 21/b ve GİB özelgeleri |
| 🔎-4 | GY md. 57 teyidi (kur) | Gümrük Yönetmeliği resmî metni |
| 🔎-5 | Beyannamede kalem bazında yuvarlama ve navlun dağıtım uygulaması | Gümrük mevzuatı / BİLGE uygulaması; Serdar Bey'in gümrük müşaviri gözlemi |
| 🔎-6 | VUK ve TMS 2 maliyet unsurları farkı (kur farkı, KKDF, finansman) | Claude taslak tablo hazırlar, ChatGPT denetler |
| 🔎-7 | 7846 kapsamındaki ithalat türlerinin tam listesi | GİB bağlantıları (ChatGPT), CB Kararı metni |

## 11. Uygulama sırası (onaydan sonra)

1. 🔎-1…7'nin kapanması (ChatGPT) → R02
2. Serdar Bey onayı: kapsam, dört sonuç, modlar, KKDF gösterimi
3. Motorun ayrılması ve R-01…R-07'nin yeşil olması; canlı davranış değişmez
4. D007-13…22 düzeltmeleri (N-01…N-08) → küçük yayın, kullanıcı onayıyla
5. Parametre dosyası (tarihli) + damga + KKDF tahmini + 7846 satırı + KDVK 21/ç (N-12…N-17, N-20)
6. Profesyonel mod: kalem tablosu, çoklu döviz, dağıtım, maktu ve önlemler (N-09…N-11, N-18)
7. Dört sonuç + Excel/PDF + test vektörü karşılaştırması (N-19, F-2)
8. Güvenlik: URL'den tutarların kaldırılması (N-21)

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

### 12.2 Regresyon altyapısı (plan §11 adım 3'ün hazırlığı; canlı motora dokunulmadı)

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
