# SNS İthalat Maliyeti 2.0 · Revizyon planı (SNS-D003 + SNS-D007-R01 yanıtı)

> Hazırlayan: Claude · 06.12.2026 · Dayanak: ChatGPT "SNS-D003 + SNS-D007-R01 – Bağımsız Denetim Bulguları" (06.12.2026) ve `17-SNS-ITHALAT-2.0-DENETIM-PAKETI.md`
> Durum: **Plan. Canlı hesap motorunda değişiklik yok.** Açık mevzuat denetimleri tamamlanıp Serdar Bey onayı alınmadan motora müdahale edilmeyecek.
> Revizyon: **R02 + R03 birleşik güncelleme, 06.12.2026** (ChatGPT "SNS-D003 + SNS-D007-R02" ve "-R03"). R02 bulguları D007-23…28 ve R02 mevzuat sonuçları (§3, §10) işlendi; D007-29…31, VUK/TMS 2 tablosu (§13), HM.sayi envanteri (§14), TR/EN/AR/FA sayı testleri (§15), birleşik bulgu tablosu (§2), 15 takip kalemli açık mevzuat listesi (§10), URL'den tutarların kaldırılması ilk geliştirme aşamasında (§11). Değişiklik özeti §16.
> **R04 (12.12.2026):** ChatGPT "SNS-D007-R04 · Bağımsız denetim, birinci aşama" — Python ikizi çalıştırıldı, R-01…R-05 tamam. Yeni bulgular D007-32…35 işlendi (§2, §9.2, §10, §13, §15, §16.2). VUK md. 262 metni birincil kaynaktan (GİB) okundu. Canlı hesap motoru değişmedi.
> **R04 ikinci aşama (12.12.2026):** D007-32…35 prensip olarak kabul edildi; ek şartlar işlendi. Yeni bulgular D007-36…38 (KKDF ödeme koşulları, kalem bazlı karma ödeme, KKDF kuru). 2018/4 Genelgesi Ek-1 Örnek 1 ve 2 resmî regresyon testi olarak `taslak/ithalat-2.0-regresyon` dalına eklendi (3b61a76). Açık mevzuat maddeleri kapatılmadı; canlı motor ve `HM.sayi` değişmedi.
> **R04 üçüncü aşama (12.12.2026):** D007-39 (KKDF transfer zamanlaması), D007-40 (finansman giderlerinde tarih sınırları, özel hesap dönemi) ve D007-41 (alan bazlı ekonomik doğrulama) işlendi. Regresyon taslağı `9e10efc`: transfer senaryoları 17/17, finansman senaryoları 15/15 (taslak referans); eşlik ve mevzuata uygun sonuç ayrı raporlanıyor. Açık mevzuat maddeleri kapatılmadı; canlı motor ve `HM.sayi` değişmedi.
> **R04 dördüncü aşama (12.12.2026):** D007-38 güncellendi (KKDF kuru: 2014/6852 BKK md. 1/1, tescil tarihli TCMB gösterge döviz alış kuru; kısmen doğrulanmış kalır), D007-40 ek şartı (VUK 174 doğrulandı; kıst hesap dönemi; sınır günü dahil uygulama yorumu kabul), D007-34 kararı korundu (262 ve 274 birlikte; emtiada dört vergide seçim yok, nihai sınıflandırma bekliyor), yeni D007-42 (transfer iptali, 2014/22). Regresyon taslağı `a23e673`. Takip kodları korundu; açık maddeler kapatılmadı; canlı motor ve `HM.sayi` değişmedi.
> R02 metni 06.12.2026 01:50'de ulaştı; önceki sürümdeki yer tutucular dolduruldu.
> İşaretler: ✅ **Kabul** · ⚖️ **Kabul, kapsam notuyla** · ❌ **İtiraz** · 🔎 **Açık araştırma**

## 0. Özet

| Grup | Bulgu | ✅ | ⚖️ | ❌ | 🔎 | ⏳ |
|---|---|---|---|---|---|---|
| A. Matematik | 1 | 1 | – | – | – | – |
| B. Kod, test ve mevzuat (D007-13…42) | 30 | 28 | 2 | – | – | – |
| C. Mevzuat (C-1…C-8, C-4a) | 9 | 7 | 1 | – | 1 | – |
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

## 2. Birleşik bulgu tablosu D007-13…42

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
| D007-23 | R02 | Oranlarda genel %100 üst sınırı olmamalı; bazı ÖTV oranları %100'ü aşabilir | Eski N-02 "%100 üstü oran → hata" diyordu (Claude hatası) | ✅ | Vergi türüne özgü doğrulama: KDV yalnız yürürlükteki oran kümesinden; GV, İGV, EMY, önlemler ve ÖTV ≥ 0, genel tavan yok. Türün olağan aralığı dışında **uyarı** verilir, hesap durmaz. Oran kümeleri tarihli parametre dosyasından gelir | N-02 (yeni) |
| D007-24 | R02 | Muhasebesel stok maliyeti gümrük kıymetinden değil, muhasebeleştirilen ticari bedelden başlamalı | Bugünkü motor ve eski §7 satır 3 gümrük kıymetinden başlıyordu | ✅ | Stok maliyeti = ticari bedel (muhasebe kuruyla) + §13'teki maliyet unsurları. Gümrük kıymeti yalnız vergi matrahıdır. İki büyüklük arasındaki fark (kur farkı, gözetim farkı, kıymet düzeltmeleri) mutabakatta ayrı satır | N-24 |
| D007-25 | R02 | Ekonomik maliyette kur farkı ve finansman gideri mükerrer sayılmamalı | Eski §7 satır 4: "3 + finansman + ödeme/gümrük kuru farkı". 3'e VUK 262/c ile giren faiz ve kur farkı ikinci kez eklenebiliyordu | ✅ | Her tutar tek kaynak etiketi taşır (`stok`, `donemGideri`, `ekonomik`). Ekonomik maliyet = 3 + yalnız `donemGideri` ve `ekonomik` etiketli tutarlar. Kur farkı ödeme kuru − muhasebe kuru üzerinden bir kez hesaplanır | N-25 |
| D007-26 | R02 | Hamilton: önce aşağı yuvarlama, sonra kalan kuruşların dağıtımı | Eski D-12 "kuruşa yuvarlanır" diyordu; yuvarlama yönü belirsizdi | ✅ | Her pay kuruşa **aşağı** yuvarlanır (floor). Toplamdan eksik kalan kuruş sayısı, atılan kesri en büyük olan kalemlerden başlayarak birer kuruş dağıtılır; eşitlikte kalem sırası | N-09, N-26 |
| D007-27 | R02 | Kur ilan tarihi ile yürürlük tarihi ayrı tutulmalı; hafta sonu ve tatil senaryoları | Bugün yalnız tek bir "kur tarihi" var (üst bant) | ✅ | Kur kaydı: `ilanTarihi`, `yururlukBaslangic`, `yururlukBitis`, `tur`, `kaynak`. Gümrük kuru tescil anında yürürlükte olan kayıttan seçilir. Hafta sonu ve resmî tatilde son ilan edilen kur geçerliliğini korur (kural 🔎-4'te teyit edilecek) | N-27a–d |
| D007-28 | R02 | URL'deki hassas maliyet tutarları ilk geliştirme aşamasında kaldırılmalı | §14.2: üç zincir tutar taşıyor | ✅ | §11 adım 1. R-06 ve R-07 aktarım yolundan bağımsız hâle getirildi (§9.1) | N-21, R-06, R-07 |
| D007-29 | R03 | İndirilemeyen KDV'nin stok maliyetine otomatik eklenmesi genel kural olmamalı | Eski N-17 "stok maliyetine eklenir" diyordu | ✅ | Sınıflandırma kullanıcı seçimi ve iki görünüm (§13): VUK'ta işin mahiyetine göre maliyet veya gider; TMS 2'de geri alınamayan vergiler stok maliyetinde. Varsayılan yok; seçim raporda yazılır | N-17 (yeni) |
| D007-30 | R03 | Maktu ve oransal vergiler her durumda toplanmamalı | Eski N-18 "ikisi toplanır" diyordu | ✅ | Birleşim türü parametresi: `toplam` (karma), `buyuk` (hangisi yüksekse / asgari maktu), `azami` (tavan); tarife satırından gelir, varsayılan yok | N-18a–d (yeni) |
| D007-31 | R03 | "Stok maliyeti ≤ nakit çıkışı" genel doğrulama kuralı olmamalı | Eski N-19 bu eşitsizliği kuruyordu | ✅ | Eşitsizlik yerine **mutabakat**: nakit − stok maliyeti = kalem kalem açıklanan farklar (indirilebilir KDV, gider yazılanlar, ödeme/muhasebe kuru farkı, teminat, finansman); kalan fark ≤ 1 kuruş | N-19 (yeni) |
| D007-32 | R04 | VUK 262/c: stoklara girişten sonraki kredi faizi ve kur farkı zorunlu dönem gideri değil, **maliyet veya gider seçimi** | §13 M-11 "Gider (262/c sınırı)" diyordu; GİB metni (7338 sonrası): stoklara girişe kadarki kısım maliyete dahil, "diğer kısımlarını maliyet bedeline ithal etmekte veya genel giderler arasında göstermekte mükellefler serbesttirler" | ✅ | M-11 ve M-12 düzeltildi: girişe kadar maliyet (zorunlu), sonrası mükellef seçimi; seçim raporda yazar, varsayılan yok. Emtiada sınır stoklara giriş tarihi, diğer kıymetlerde envantere alındığı hesap dönemi sonu (M-10). N-28 **Ek şart (R04-2):** satıcı vade farkı ile banka kredi faizi aynı hukuki sınıfa otomatik konmaz; M-12 ikiye ayrıldı (M-12a kredi faizi, M-12b satıcı vade farkı 🔎). |
| D007-33 | R04 | VUK 262/ç: stoklara giriş tarihine kadarki depolama ve sigorta maliyete dahil; tescil tarihi ≠ stoklara giriş tarihi | §13 M-15 "Tescil sonrası depolama 🔎" sınırı tescile bağlıyordu | ✅ | İki ayrı tarih alanı: tescil tarihi (vergiler ve gümrük kuru) ve stoklara giriş tarihi (262/c ve 262/ç sınırı). Girişe kadarki depolama ve sigorta VUK'ta maliyet; sonrası gider. Stoklara giriş tarihi girilmeden bu kalemler sınıflandırılmaz. M-15, N-29 **Ek şart (R04-2):** tahmini ve gerçekleşen maliyet modları ayrı; tahmini modda stoklara giriş tarihi henüz yoksa hesap engellenmez (§4 D-13). |
| D007-34 | R04 | VUK 262 son fıkralardan biri: ÖTV, indirilemeyen KDV, BSMV ve KKDF için maliyet/gider seçimi "(emtia hariç)" diğer kıymetlere tanınmış; genel kullanıcı seçimi emtiada uygulanamaz | D007-29 ve M-8 seçimi genel kural olarak kurmuştu | ✅ | Kıymet türü zorunlu alan: **emtia** / **duran varlık (diğer iktisadi kıymet)**. Duran varlıkta dört vergi için seçim (262 son fıkra). Emtiada seçim sunulmaz; her vergi için ayrı mevzuat doğrulaması tamamlanana kadar otomatik sınıflandırma yok, "mevzuat doğrulaması bekliyor" gösterilir (takip 16). M-6, M-8, M-9, M-17, N-17, N-30 **R04-4:** VUK 262 ve 274 birlikte değerlendirilir; emtiada dört vergi için genel gider/maliyet seçimi sunulmaz (karar korundu); her verginin özel hükümleri doğrulanmadan nihai sınıflandırma yok. Regresyon F-22…F-26 (emtiada 'seçim sunulmaz; nihai sınıflandırma bekliyor', diğer kıymette 'seçim, nihai değil'). Takip 16 🔎 |
| D007-35 | R04 | Python ikizi ile JavaScript sayı ayrıştırıcısı uyumsuz; N-04 ile dile özgü kurallar tutarsız; 2.0 ölçütü raporlanmıyor | Claude doğruladı: 6 vektör ayrışıyor, hepsi Arapça-Hint/Farsça rakam (Python `\d` ve `float()` Unicode rakam okur, JS okumaz); Python 12 / JS 9 doğru | ✅ | İkiz ASCII kipine alındı; `sayi_parite_testi.py` 25/25 eşlik (`taslak/ithalat-2.0-regresyon`, 89975dd). Sonuç kasıta ve `beklenen_2_0`'a göre ayrı raporlanır. N-04 dile özgü kurala bağlandı (öneri, onaya). Kapsam: `HM.sayi` kullanan 52 araç (§14.1). §15, N-04, N-31 **Ek şart (R04-2, N-04 prensip olarak kabul):** tutar, kur, yüzde ve miktar için ayrı ondalık kuralları (§15.1); belirsiz girdide açık onay; Arapça ve Farsça rakamlar yeni motorda; geçersiz girdi sessizce sayıya çevrilmez. |
| D007-36 | R04-2 | KKDF ödeme koşulları ayrı değerlendirilmeli; transfer süresi kuralı genelge ilişkisi kesinleşmeden sabitlenmemeli | Plan C-2/C-3 ve takip 1'de transfer süresi tek kural gibi geçiyordu | ✅ | Ayrı girdiler: ödeme şekli (beyanname kodu), tescil tarihi, ödeme tarihi, transfer tarihi, tevsik belgesi (fatura veya proforma tarih/numara, sözleşme/sipariş), Transfer Bildirim Formu (TBF) bilgisi. Transfer süresine bağlı KKDF kararı 2011/16, 2017/20 ve 2018/4 genelgelerinin güncel ilişkisi doğrulanana kadar **otomatik verilmez**; araç "mevzuat doğrulaması bekliyor" gösterir. Takip 1 açık kalır. N-32 |
| D007-37 | R04-2 | 2018/4 Genelgesi: kalem bazlı karma ödeme dağıtımı, istisnalar, bedelsiz ve özel takas ayrı; Ek-1 Örnek 1 ve 2 resmî regresyon | Plan N-15 "yalnız vadeli kısım için tahmin" diyordu; kalem dağıtımı tanımsızdı | ✅ | Genelge Ç bölümü: ödeme şekilleri toplam içindeki oranlarıyla kalemlere dağıtılır; bedelsiz ve özel takas toplamdan ayrı; KKDF yalnız vadeli ödeme şekillerinden; özel takas KKDF'si müstakil beyan; muafiyet/istisna kaleminde beyan yok (dayanak 44 numaralı haneye). Peşin ödemeler grubu: 2 Peşin, 3 Vesaik Mukabili, 12 Akreditif. Resmî testler R-K1 ve R-K2 (`araclar/kkdf_2018_4_ornekleri.json`, `kkdf_ornek_testi.py`; taslak referans dağıtımla tamam: 18,00 ve 27,60 TL). N-15 güncellendi, N-33 |
| D007-38 | R04-2 | KKDF kuru: döviz alış kuru ve 991 kodu doğrulandı; kurun kesin tarihi ve sonraki düzenlemeler açık | Plan C-3 ve takip 2 ile uyumlu | ✅ | Ticaret Bakanlığı 17.10.2014 açıklaması: döviz alış kuru, 991 tahsilat kodu ✅. KKDF kurunun hangi tarihin kuru olduğu (tescil mi, ödeme mi) ve 2014 sonrası düzenlemeler 🔎; kur türü parametresi D-4'te ayrı (KKDF kuru), tarih kuralı doğrulanana kadar araç kur tarihini kullanıcıya sorar ve raporda yazar. Takip 2 🟡 kalır **R04-4:** 2014/6852 sayılı BKK md. 1/1 (RG 16.10.2014/29147; md. 2: yayımı takip eden yedinci gün yürürlük → 23.10.2014): fon kesintisi gümrük beyannamesinin tescil edildiği tarihteki gösterge niteliğindeki TCMB döviz alış kuru esas alınarak hesaplanır (Claude ikincil kaynaktan da okudu; RG asıl nüshası ve sonraki değişiklik zinciri tamamlanmadı). Araç kur tarihini serbest seçtirmez; tescil tarihine bağlı TCMB döviz alış kuru **önerir** (D-15). Kur kaydında yayım ve geçerlilik tarihi ayrı; seçim geçerlilik tarihine göre. Tescil günü için kayıt yoksa (hafta sonu, tatil, veri eksik) otomatik önceki/sonraki güne geçilmez: 'kur bulunamadı' (🔎). Regresyon K-01…K-08. Takip 2 🟡 kalır. N-37 |
| D007-39 | R04-3 | KKDF transfer zamanlaması: 2018/4'ün 2017/20'yi kısmen değiştirdiği resmî duyuruyla doğrulandı; 2011/16'daki tescil tarihine kadar ödeme, iki iş günü içinde transfer ve valör istisnası ayrı senaryolar olmalı | D007-36 kuralı sabitlememişti; senaryo yoktu | ✅ | Ticaret Bakanlığı duyurusu (05.03.2018): 2017/20'yi değiştiren 19.02.2018 tarihli 2018/4 Genelgesi yayımlandı ✅. 2011/16 birincil metinden okundu: bedel tescil tarihine kadar (tescil günü dahil) bankaya yatırılır; banka en geç iki iş günü içinde transfer eder; işlem günü sayılmaz, son gün resmî tatilse izleyen ilk iş günü; tescilden önce veya tescil günü transfer edilmişse süre aşımı KKDF doğurmaz. Genelge hafta sonunu ayrıca anmıyor → cumartesi yorumu 🔎 (senaryo T-10 'belirsiz'). Regresyon T-01…T-17 (`kkdf_transfer_senaryolari.json`): normal, tescil günü ödeme, tescil günü transfer, ödeme tescilden sonra, gecikmiş transfer, valör istisnası, resmî tatil (arada ve son gün), hafta sonu (üç yorum), transfer tarihi yok, vadeli şekiller, vesaik mukabili. 2.0 her senaryoda '2011/16 ön değerlendirme' gösterir, kesinlik 'kesin değil'; yürürlük zinciri tamamlanmadan kesin karar yok. Takip 1 açık. N-34 |
| D007-40 | R04-3 | Finansman giderlerinde VUK 262/c tarih sınırları; özel hesap dönemi | Plan M-11/M-12a yalnız emtia sınırını yazıyordu; dönem sonu varsayımı tanımsızdı | ✅ | Emtiada stoklara giriş tarihine kadar, diğer iktisadi kıymetlerde envantere alındığı hesap döneminin sonuna kadar kredi faizi ve kur farkı zorunlu maliyet; sonrası seçim (VUK 262/c, birincil metin ✅). Hesap dönemi parametresi (D-14): takvim yılı veya özel hesap dönemi başlangıcı; 31 Aralık sabitlenmez. Regresyon F-01…F-15 (`finansman_donem_senaryolari.json`); iki senaryoda 31 Aralık sabitlemesi yanlış sonuç verirdi (F-08, F-10). Sınır günü 'kadar' ifadesiyle dahil sayıldı (öneri). Satıcı vade farkı açık (takip 17). N-35 **R04-4:** VUK 174 GİB kanun metninden doğrulandı (ChatGPT). Kıst hesap dönemi eklendi (işe başlama, işi bırakma; özel dönemle birlikte). Sınır günü dahil sayımı uygulama yorumu olarak kabul edildi. Regresyon F-16…F-21; toplam 26/26. N-38 |
| D007-41 | R04-3 | Alan bazlı ekonomik doğrulama: vergi oranında genel %100 sınırı olmasın, ödeme payında olsun; miktar ölçü birimine göre; eşlik ve doğru sonuç ayrı raporlansın | §15.1 'yüzde 0–100' tek kuraldı; miktar tek kurala bağlıydı; eşlik 38/38 doğruluk gibi okunabiliyordu | ✅ | §15.1 yeniden yazıldı: vergi oranı (≥ 0, üst sınır yok; tarifeye uygunluk ayrı denetlenir) ve ödeme payı (0–100; paylar toplamı ≤ 100) ayrı alan; miktar kuralı ölçü biriminden gelir (adet, çift, takım tam sayı; kg, m, m², m³, l kesirli; birim seçilmeden miktar okunmaz). Vektör 48 (yeni 10). Raporlar iki bölüm: eşlik 48/48 · doğru sonuç 17/48 (bugünkü motor, 2.0 hedefine göre); `regresyon_ozeti.py` iki ölçüyü ayrı sütunlarda verir. N-36 |
| D007-42 | R04-4 | Transfer iptali ve gerçekleştirilememe: 2014/22 Genelgesi | Plan transferin sonradan iptalini ele almıyordu | ✅ | 2014/22 (27.10.2014) md. 4 Bakanlık PDF'inden okundu: tescilden önce veya tescil günü transfer tevsik edilirse KKDF kesilmez; bankalarca transferin kısmen veya tamamen iptal edildiği, gerçekleştirilemediği vb. bildirilirse KKDF ve bağlı alacaklar tahsil edilir. Genelgede gecikme, faiz, ceza ve kur hükmü yok. 2.0: ilk ödeme durumu (beyan anı, 2011/16 ön değerlendirmesi) ile sonradan gerçekleşen ödeme durumu ayrı tutulur, ilk durum değiştirilmez; iptal veya gerçekleşmemede 'KKDF yeniden değerlendirme gerekli' uyarısı ve etkilenen tutar; KKDF tutarı, gecikme ve ceza hesaplanmaz. Regresyon I-01…I-08 (tam iptal, kısmi iptal, gerçekleştirilemedi, olay yok, ilk durum belirsiz, ilk durum vadeli, iptal tutarı aşımı, yeniden transfer). Takip 1 açık. N-39 |

## 3. Mevzuat bulguları (C)

| # | Bulgu | Claude kontrolü | Karar | 2.0 davranışı |
|---|---|---|---|---|
| C-1 | KKDF yalnız ödeme şekline göre belirlenemez; 2015/7511 sayılı BKK sıfır oranlı GTİP'ler ve diğer istisnalar | Doğrulandı. 2015/7511 sayılı BKK (RG 10.04.2015, 29322) ekli listedeki malların kabul kredili, vadeli akreditif ve mal mukabili ithalatında KKDF %0 (TÜRMOB sirküleri, EY Gümrükte Gündem) | ✅ | KKDF = ödeme şekli × GTİP istisna kontrolü. Liste otomatik eşlenmez; kullanıcı "listede / değil / bilmiyorum" seçer. "Bilmiyorum"da iki senaryo gösterilir |
| C-2 | Vesaik mukabili, ithalattan önce ödeme şartı sağlanınca KKDF dışında kalabilir; güncel genelge | **R02 düzeltmesi:** 2009/110 sayılı Genelge **mülga** (2011/5 ile kaldırıldı; Ticaret Bakanlığı genelge listesi), dayanak olarak kullanılmaz. Zincir: 2011/5'i kaldıran 2011/16 sayılı Genelge peşin, akreditifli ve vesaik mukabili ödemelerin KKDF'ye tabi olmadığını belirtiyor (orgtr metni); 2017/20 ve sonraki değişiklikler araştırılacak | 🔎 | Kesinleşene kadar vesaik mukabili için otomatik oran yok. Ödeme tarihi girilir; tescilden önce ödenmişse "KKDF uygulanmayabilir, tevsik edin" uyarısı |
| C-3 | KKDF matrahı, kur türü ve tarihi kesinleşmeden otomatik hesap yok; kısmi peşin/kısmi vadeli desteklensin | **R02:** KKDF vadeli ithalatta gümrükte 991 kodu ile tahsil ediliyor; beyannamede **döviz alış kuru** esas alınıyor (Ticaret Bakanlığı açıklaması, 17.10.2014; Claude açıklamayı okudu). Kurun tarihi açıklamada yok | ✅ (kur tarihi 🔎) | KKDF kuru ayrı parametre (§5). Tarih kesinleşene kadar tahmin "kesinleşmemiş" etiketiyle ve toplamlardan ayrı. Ödeme planı tablosu (tutar, şekil, tarih) |
| C-4 | Damga vergisi 2026: 1.605,80 TL; DVK (1) sayılı tablo IV/2-c; 71 Seri No.lu Tebliğ; beyanname bazında | Tutar KPMG ve muhasebetr ile tutarlı. Tablo yeri muhasebetr listesindeki sıralamayla uyumlu (b. vergi beyannameleri, c. gümrük idarelerine verilen beyannameler) | ✅ | Parametre: beyanname başına 1.605,80 TL (01.01.2026–31.12.2026). Beyanname sayısı girdisi. KDV matrahına girişi 🔎 (C-4a) |
| C-4a | Damga vergisinin KDV matrahına dahil olup olmadığı | **Kapandı (R02):** KDV Genel Uygulama Tebliği (GİB 2026 derlemesi, s. 212) ve GİB özelgesi (11.11.2016) | ✅ | `kdvMatrahina: true` |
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
| D-4 | Dört kur türü ayrı: gümrük, KKDF, fiilî ödeme, muhasebe (R02) | ✅ | §5 |
| D-5 | Gümrük kıymeti ve fiilî ticari bedel ayrı | ✅ | §5 |
| D-6 | İGV, EMY, damping, telafi, korunma, maktu vergiler ayrı veri türleri | ✅ | Ortak yapı: `{tur, oran?, maktu?, birim?, paraBirimi?, matrah: 'kiymet'|'miktar', kdvMatrahina, otvMatrahina}` |
| D-7 | Gözetim farkı otomatik olarak mal bedeline eklenmez | ✅ | Paketle uyumlu; yalnız uyarı |
| D-8 | Beyanname bazlı yükler mükerrer hesaplanmadan kalemlere dağıtılır | ✅ | Tek kayıt, dağıtım payları; toplam = kayıt (test) |
| D-9 | ÖTV ve KDV matrahlarından önce dağıtımlar tamamlanır | ✅ | Hesap sırası (§6) |
| D-10 | Farklı para birimlerinde dağıtım ortak para birimine çevrilerek | ✅ | Dağıtım anahtarı TL karşılıklarla hesaplanır (gümrük kuru) |
| D-11 | Farklı ölçü birimleri doğrudan toplanmaz | ✅ (Claude hatası) | Miktar oranında dağıtım yalnız tüm kalemlerin birimi aynıysa açılır; değilse ağırlık veya kıymet zorunlu |
| D-12 | "En büyük kaleme ekleme" ile "en büyük kalan" karıştırılmamalı | ⚖️ (Claude hatası) | **Seçim: en büyük kalan (Hamilton).** D007-26 ile kesinleşti: paylar kuruşa aşağı yuvarlanır, eksik kuruşlar atılan kesri en büyük kalemlerden başlayarak birer birer dağıtılır; eşitlikte kalem sırası. Beyannamedeki uygulamayla uyumu takip kalemi 13'te |
| D-13 | Tahmini ve gerçekleşen maliyet modları (D007-33 ek şartı, R04-2) | ✅ | **Tahmini mod** (sipariş/teklif aşaması): tescil ve stoklara giriş tarihleri öngörüdür; boş olabilir, hesabı engellemez; tarihe bağlı sınıflandırmalar (262/c, 262/ç) kullanıcının öngördüğü tarih veya "girişe kadar" varsayımıyla yapılır ve sonuçlar "tahmini" etiketlidir. **Gerçekleşen mod** (gümrüklenmiş ithalat): tescil ve stoklara giriş tarihleri zorunlu; eksikse ilgili kalemler sınıflandırılmaz, uyarı. Rapor her sayfada modu yazar. |
| D-14 | Hesap dönemi parametresi (D007-40, R04-3) | ✅ | Diğer iktisadi kıymetlerde 262/c sınırı 'envantere alındığı hesap döneminin sonu'dur. Araç hesap dönemini sorar: takvim yılı (öntanımlı seçili ve görünür) veya özel hesap dönemi başlangıcı (gün-ay). Dönem sonu bu parametreden hesaplanır; kodda 31 Aralık sabiti yoktur. Diğer kıymette dönem girilmemişse sınıflandırma yapılmaz (F-15). Dayanak VUK md. 174 (R04-4: ChatGPT GİB kanun metninden doğruladı). **Kıst hesap dönemi (R04-4):** işe başlamada dönem başlangıcı işe başlama günü, işi bırakmada dönem sonu işi bırakma günü; envanter tarihi bu aralığın dışındaysa hata. |
| D-15 | KKDF kur önerisi (D007-38, R04-4) | ✅ | Kur alanı KKDF için tescil tarihine bağlı TCMB döviz alış kurunu önerir; kaynak, yayım ve geçerlilik tarihleri raporda yazılır. Kullanıcı farklı kur girebilir; öneri ve fark raporda kalır, sonuç 'kesin değil'. Efektif veya satış kuru, TCMB dışı kaynak kullanılmaz. Hafta sonu, tatil ve kur bulunamaması 🔎: otomatik geçiş yok. |

## 5. Kur ve bedel modeli (D-4, D-5, D007-17)

| Kavram | Tanım | Kullanıldığı yer |
|---|---|---|
| Gümrük kuru | Yükümlülüğün başladığı (tescil) tarihte yürürlükte TCMB döviz satış kuru (GK md. 30) | Gümrük kıymeti, gümrük vergileri, ÖTV ve KDV matrahı |
| KKDF kuru (R02) | Döviz alış kuru (Ticaret Bakanlığı, 17.10.2014); esas tarih 🔎 (takip 2) | KKDF tahmini |
| Ödeme kuru | Mal bedelinin fiilen ödendiği gün bankanın uyguladığı kur (kısmi ödemelerde her ödeme için) | Toplam nakit ihtiyacı |
| Muhasebe kuru | Kayıt tarihindeki TCMB döviz alış kuru veya işletmenin politikası; dönem sonu VUK 280 | Stok maliyetinin başlangıcı (D007-24), kur farkı |

**Kur kaydı (D007-27):** her kur değeri `{tur, paraBirimi, deger, ilanTarihi, yururlukBaslangic, yururlukBitis, kaynak}` olarak tutulur. Hesap, işlem tarihinde yürürlükte olan kaydı seçer; ilan tarihi raporda ayrıca yazılır.

**Bedeller:**
- **Gümrük kıymeti:** satış bedeli ± GK md. 27–28 düzeltmeleri; navlun ve sigorta giriş yerine kadar.
- **Ticari bedel:** faturada fiilen ödenen tutar, iskonto ve ödeme planıyla.

Basit modda dört kur varsayılan olarak aynı kabul edilir ve ekranda bu varsayım yazılır. Profesyonel modda her biri ayrı girilir.

## 6. Hesap sırası (2.0, D-9 ile)

1. Girdi doğrulama (D007-14/15/16)
2. Kalem bazında ticari bedel (döviz) → gümrük kuru ile TL (vergi matrahı için); ayrıca muhasebe kuru ile TL (stok maliyeti için, D007-24)
3. Navlun ve sigorta dağıtımı (D-10, D-11, D-12) → kalem gümrük kıymeti
4. Kalem bazında GV, İGV/EMY, önlemler (oransal ve maktu)
5. Beyanname bazlı yükler (damga, KKDF tahmini, tescil öncesi giderler) → kalemlere dağıtım (D-8)
6. ÖTV (oransal, maktu, asgari maktu; I sayılı listede teminat tutarı ayrı)
7. KDV matrahı (KDVK 21 a–ç) → KDV; 7846 kapsamı ayrı satır (C-6)
8. Dört sonuç (§7); her tutar tek kaynak etiketiyle (D007-25) ve mutabakat (D007-31)
9. Birim maliyet (kalem bazında; farklı birimler toplanmaz)

## 7. Dört sonuç ekranı (E) · ⚖️

| # | Sonuç | İçerik | Kapsam notu |
|---|---|---|---|
| 1 | Gümrükte ödenecek | GV + İGV/EMY + önlemler + ÖTV (teminat hariç) + damga + KKDF (kesinleşince) + KDV | — |
| 2 | Toplam nakit ihtiyacı | Ticari bedel (ödeme kuruyla) + navlun + sigorta + 1 + ÖTV teminatı (varsa) + tescil öncesi ve sonrası giderler + giderlerin KDV'si | Teminatın nakit mi banka teminatı mı olduğu kullanıcı seçimi |
| 3 | Muhasebesel stok maliyeti | **Muhasebeleştirilen ticari bedelden başlar (D007-24)**, sonra VUK md. 262 ve 274 çerçevesinde unsur unsur eklenir (§13). Gümrük kıymeti başlangıç değildir. İndirilemeyen KDV ve seçimlik unsurlar kullanıcının sınıflandırmasına göre (D007-29). **TMS 2 görünümü ayrı sekmede** | §13'teki 🔎 satırlar kesinleşene kadar ilgili unsur "sınıflandırma bekliyor" etiketiyle gösterilir |
| 4 | Ekonomik maliyet | 3 + yalnız 3'e girmemiş (`donemGideri` veya `ekonomik` etiketli) tutarlar: stoğa giriş sonrası faiz ve kur farkı, finansman nitelikli banka masrafları, diğer ticari giderler. **Hiçbir tutar iki kez sayılmaz (D007-25)** | Yönetim bilgisi; vergi veya muhasebe sonucu değildir. Ekranda bu açıklama yer alır |

**Kâr marjı aracına aktarım:** varsayılan 3 (muhasebesel). Kullanıcı 4'ü seçebilir.

## 8. Raporlama ve güvenlik (F)

| # | Bulgu | Karar | Uygulama |
|---|---|---|---|
| F-1 | Excel ve PDF | ✅ | Paket §13 |
| F-2 | Excel formülleri ve JS motoru aynı test vektörleriyle karşılaştırılmalı | ✅ | Test vektörleri JSON olarak tutulur. JS motoru, Python ikizi ve Excel (LibreOffice ile yeniden hesaplanmış) aynı vektörlerde kuruşu kuruşuna eşleşmeli; fark varsa derleme durur |
| F-3 | Faturalar, tedarikçi ve maliyet verileri analitiğe gönderilmez; hassas veri URL'ye yazılmaz | ✅ | Hesap tamamen tarayıcıda yapılır. Metricool ve Cloudflare'e yalnız sayfa görüntüleme gider; form değerleri gönderilmez (olay izleme yok). Paylaşım bağlantısı yalnız kullanıcı isterse ve yalnız tutarsız parametrelerle (mod, para birimi) oluşur. **Mevcut `#cif=` ve kâr marjı aktarımındaki `#maliyet=` tutar taşıyor:** 2.0'da bunun yerini sekme içi `sessionStorage` aktarımı alır; URL'de tutar kalmaz (Navlun sessionStorage tasarımı ile birlikte) |

## 9. Test planı · iki ayrı küme

### 9.1 Regresyon (bugünkü motorun davranışını korur)

Amaç: bugünkü motorun **doğru olduğu bağımsız olarak doğrulanmış** davranışını (S1–S4, ChatGPT R01) 2.0'da korumak. **R02 kararı: bilinen hatalı davranışı koruyan regresyon testi yazılmaz.** Bu yüzden önceki sürümdeki H-15/16 vektörleri ve ikizdeki "bugünkü hatalı sonuç" doğrulaması kaldırıldı; düzeltilmiş davranış §9.2 ve §15'te test edilir.

| Kod | Senaryo | Beklenen |
|---|---|---|
| R-01 | S1 örnek veri, kur 50,8999 | Vergiler 2.123.865,52 · maliyet 6.251.842,53 · birim 6.251,84 TL |
| R-02 | S2 KDV indirilemez | Maliyet 7.495.211,03 TL |
| R-03 | S3 ÖTV %20, harç 5.000, öncesi 10.000 | Vergiler 3.627.507,72 · maliyet 7.513.211,03 TL |
| R-04 | S4 KDV %10, GV %0, İGV %0 | Vergiler 533.634,55 · maliyet 5.371.345,52 TL |
| R-05 | S5 mal bedeli 0 | Sonuç "–" |
| R-06 | FOB/CIF aracından ithalata aktarım (aktarım yolundan bağımsız) | İthalat aracında mal bedeli = FOB/CIF aracının gösterdiği CIF; navlun boş |
| R-07 | İthalattan kâr marjına aktarım (aktarım yolundan bağımsız) | Kâr marjı aracında maliyet = 6.251,84 |

**Not:** R-03'te "diğer harç" alanı 2.0'da ayrı türlere bölünecek. Regresyon, bu tutarı "türü belirtilmemiş diğer yük" olarak aynı matrahlara ekleyen geçiş alanıyla çalıştırılır.

### 9.2 Düzeltilmiş davranış (yeni senaryolar)

| Kod | Konu | Beklenen davranış |
|---|---|---|
| N-01 | D007-13 | CIF aktarımında navlun ve sigorta kilitli; kilit açılmadan eklenemez |
| N-02 | D007-14, D007-23 | Negatif tutar veya oran → hata, hesap yok. KDV oranı yürürlükteki kümede değilse → hata. ÖTV %220 gibi %100 üstü oranlar kabul edilir; türün olağan aralığı dışı → yalnız uyarı |
| N-03 | D007-15 | "1000abc" → hata |
| N-04 | D007-16, D007-35 | Dile özgü kural (öneri, onaya): TR alanında "1.500" → 1500, "1.500,50" → 1500,50, **"1,500" → belirsiz, onay sorulur**; EN alanında "1,500" → 1500, "1,500.50" → 1500,50, **"1.500" → belirsiz**; Arapça/Farsça ayırıcılar (٬ ٫) ve rakamlar kesin okunur; karışık yazım (Arapça rakam + Latin virgül) belirsiz. Okunan değer her durumda alan altında gösterilir |
| N-05 | D007-19 | "%0 oran" ile "istisna" raporda ayrı |
| N-06 | D007-20 | Kur tarihi ≠ tescil tarihi → uyarı |
| N-07 | D007-21 | "Örnek" tüm alanları ve seçimleri yükler; önceki seçimler kalmaz |
| N-08 | D007-22 | "Temizle" bütün işlem bilgilerini siler; kur son TCMB kuruna döner |
| N-09 | Çok kalem + kıymet oranında dağıtım (D007-26) | Pay toplamı = navlun, kuruşu kuruşuna; paylar önce aşağı yuvarlanır, kalan kuruşlar en büyük kesirden başlayarak dağıtılır |
| N-10 | Farklı birimler | Miktar oranında dağıtım seçeneği kapalı |
| N-11 | Farklı para birimleri | Dağıtım TL karşılıklarla; sonuç para birimi sırasından bağımsız |
| N-12 | Damga | Beyanname başına 1.605,80 TL (2026); iki beyanname → 3.211,60 TL; kalemlere dağıtım toplamı korur |
| N-13 | KKDF, kabul kredili, listede değil | "Kesinleşmemiş tahmin" etiketi; toplamlardan ayrı |
| N-14 | KKDF, 2015/7511 listesinde | %0 |
| N-15 | KKDF, kısmi peşin/kısmi vadeli (D007-37) | Ödeme şekilleri toplam içindeki oranlarıyla kalemlere dağıtılır; KKDF yalnız vadeli paylardan; bedelsiz ve özel takas ayrı (R-K1, R-K2) |
| N-16 | ÖTV (I), teminat | Teminat KDV matrahına girer, gümrükte ödenecek ÖTV'ye girmez (KDVK 21/ç) |
| N-17 | 7846 kapsamı "evet" (D007-29; R04: yalnız duran varlıkta seçim, D007-34) | KDV "indirimi kabul edilmeyen KDV" satırında. Sınıflandırma seçilmeden stok maliyeti sonucu "seçim bekliyor" gösterir. "VUK: maliyet" seçilirse stoğa, "VUK: gider" seçilirse dönem giderine yazılır. TMS 2 görünümünde her iki durumda stok maliyetinde; fark satırı gösterilir |
| N-18a | Karma vergi (`toplam`) | Oransal + maktu × miktar |
| N-18b | Hangisi yüksekse / asgari maktu (`buyuk`) | max(oransal, maktu × miktar); hangisinin uygulandığı raporda |
| N-18c | Azami tavan (`azami`) | min(oransal, tavan × miktar) |
| N-18d | Birleşim türü eksik | Hesap yapılmaz, "tarife hükmü seçilmeli" hatası |
| N-19 | Dört sonuç mutabakatı (D007-31) | Nakit (2) − stok maliyeti (3) = indirilebilir KDV + gider yazılanlar + ödeme/muhasebe kuru farkı + teminat + finansman; kalan ≤ 0,01 TL. Ödeme kuru > muhasebe kuru ve < muhasebe kuru vakaları ayrı test edilir (eşitsizlik varsayılmaz). 4 = 3 + ekonomik ekler |
| N-20 | Parametre tarihi | 31.12.2026 ve 01.01.2027 tarihli hesaplarda doğru damga kaydı seçilir; boşluk → hata |
| N-21 | Güvenlik | Hesap sırasında ağ isteği yok (analitik dahil); URL'de tutar yok |
| N-24 | Stok maliyetinin başlangıcı (D007-24) | Muhasebe kuru ≠ gümrük kuru iken stok maliyeti ticari bedel × muhasebe kuru ile başlar; gümrük kıymetiyle farkı mutabakatta ayrı satır |
| N-25 | Mükerrer sayım (D007-25) | Stoğa girişe kadar oluşan kur farkı stokta ise ekonomik maliyette ikinci kez görünmez; toplam = 3 + yalnız dönem gideri ve ekonomik etiketliler |
| N-26 | Hamilton eşitlik ve sınır durumları (D007-26) | Eşit kesirde kalem sırası; tek kalem; sıfır kıymetli kalem pay almaz; 1 kuruşluk navlun üç kaleme |
| N-27a | Hafta içi tescil (D007-27) | O gün yürürlükteki kur; ilan tarihi raporda |
| N-27b | Cumartesi/pazar tescil | Son ilan edilen ve yürürlükte olan kur (kural 🔎-4 teyidine bağlı) |
| N-27c | Resmî tatil ve arife | Aynı; tatil takvimi parametre dosyasından |
| N-27d | Kur kaydı boşluğu veya çakışması | Hesap yapılmaz, hata |
| N-28 | D007-32 | Stoklara girişten sonraki faiz ve kur farkı: seçim "maliyet" → VUK stok maliyetine eklenir; "gider" → dönem gideri; seçim yapılmadan VUK stok maliyeti "seçim bekliyor". Stoklara girişe kadarki kısım her durumda maliyette |
| N-29 | D007-33, D-13 | Gerçekleşen mod: tescil 10.03, stoklara giriş 15.03 → 10–15.03 arası depolama ve sigorta VUK'ta maliyet, 15.03 sonrası gider; stoklara giriş tarihi boş → bu kalemler sınıflandırılmaz, uyarı; stoklara giriş < tescil → hata. **Tahmini mod:** stoklara giriş tarihi boş → hesap yapılır, sınıflandırma "tahmini" etiketli |
| N-30 | D007-34 | Kıymet türü "duran varlık": ÖTV, indirilemeyen KDV, BSMV, KKDF için seçim sunulur. "Emtia": seçim sunulmaz; doğrulama tamamlanana kadar "mevzuat doğrulaması bekliyor", stok maliyeti bu vergiler için kesinleşmemiş olarak işaretlenir. Kıymet türü seçilmeden hesap yapılmaz |
| N-31 | D007-35 | Sayı ayrıştırıcı eşliği: JS ve Python ikizi bütün vektörlerde aynı sonuç (38/38); 2.0 ayrıştırıcısı her vektörde `beklenen_2_0` ile aynı (sayı, hata, belirsiz); belirsizde değer ancak açık onaydan sonra kullanılır |
| N-32 | D007-36 | KKDF ödeme koşulları: ödeme şekli, tescil, ödeme ve transfer tarihleri, tevsik ve TBF ayrı girdiler; transfer süresine bağlı karar genelge ilişkisi doğrulanana kadar "mevzuat doğrulaması bekliyor" (otomatik %0 veya tahsil yok) |
| N-33 | D007-37 | **Resmî regresyon R-K1 / R-K2:** 2018/4 Ek-1 Örnek 1 (3 kalem, tamamı mal mukabili; KKDF 6 + 12 TL, 3. kalem istisna) ve Örnek 2 (7 kalem; peşin 200, vesaik 100, mal mukabili 300, özel takas 250, bedelsiz 150; KKDF 1,8 + 4,8 + 6 + 15 = 27,60 TL). KKDF 0,01 TL, peşin/vesaik payları 0,1 TL toleransla (genelge tablosu bir ondalık) |
| N-34 | D007-39 | KKDF transfer zamanlaması T-01…T-17 (`kkdf_transfer_testi.py`): her senaryoda 2011/16 ön değerlendirmesi beklenenle aynı ve kesinlik 'kesin değil'; cumartesi yorumu girilmemişse sonucu cumartesiye bağlı senaryo 'belirsiz'; transfer tarihi yoksa 'belirsiz' |
| N-35 | D007-40 | Finansman tarih sınırları F-01…F-15 (`finansman_donem_testi.py`): emtia stoklara giriş, diğer kıymet hesap dönemi sonu (takvim yılı ve iki özel dönem), sınır günleri, 31 Aralık sabitleme tuzağı (F-08, F-10), satıcı vade farkı sınıflandırılmaz, tahmini/gerçekleşen mod, dönem girilmemiş → hata |
| N-36 | D007-41 | Alan kuralları: vergi oranı `120` ve `%220` kabul, `-5` hata; ödeme payı `120` ve `100,01` hata; miktar kg `0,005`, m `12,75`, l `0,5` kabul; adet `2,5`, çift `0,5` hata; birim yoksa hata. Rapor eşliği ve doğru sonucu ayrı verir |
| N-37 | D007-38 | KKDF kur önerisi K-01…K-08 (`kkdf_kur_testi.py`): tescil günü geçerli TCMB döviz alış önerilir; seçim geçerlilik tarihine göre (yayım tarihine göre değil); cumartesi, 1 Ocak, yalnız efektif alış, TCMB dışı kaynak → 'kur bulunamadı'; kullanıcı kuru öneriyle birlikte; tescil tarihi yok → tahmini |
| N-38 | D007-40 | Kıst hesap dönemi F-16…F-21 ve emtiada dört vergi F-22…F-26 (`finansman_donem_testi.py`); 31 Aralık sabitlemesi 3 senaryoda yanlış sonuç verirdi (F-08, F-10, F-19) |
| N-39 | D007-42 | Transfer iptali I-01…I-08 (`kkdf_transfer_iptal_testi.py`): ilk durum değişmez; iptal veya gerçekleşmemede yeniden değerlendirme uyarısı ve etkilenen tutar; gecikme ve ceza hesaplanmaz; her sonuç 'kesin değil' |

Her senaryo JS motoru, Python ikizi ve (F-2) Excel'de aynı sonucu vermeli.

## 10. Açık mevzuat başlıkları · 17 takip kalemi (R02 §5; 17 numaralı paketin §15 başlıklarının tamamı korunur)

Statüler ayrı tutulur: ✅ **doğrulanmış** (birincil veya resmî kaynakla) · 🟡 **kısmen doğrulanmış** (bir kısmı doğrulandı ya da yalnız ikincil kaynak var) · 🔎 **açık araştırma**. Bir alt başlık kapanmadan kalem kapanmaz ve hiçbir başlık silinmez.

| # | Takip kalemi | Statü | Doğrulanan kısım (kaynak) | Açık kalan kısım | Paket §15 / önceki kod |
|---|---|---|---|---|---|
| 1 | KKDF ödeme şekilleri ve güncel genelge | 🔎 | 2015/7511 BKK listesindeki mallarda %0 (C-1) ✅. Peşin ödemede yükümlülük başlamadan transfer ve tevsik varsa KKDF yok (GİB özelgeleri) 🟡. 2009/110 sayılı Genelge mülga, 2011/5 ile kaldırıldı (Ticaret Bakanlığı listesi) ✅ | Güncel genelge zinciri: 2011/5 → 2011/16 → 2017/20 ve sonrası; vesaik mukabilinin güncel durumu; 2015/7511 listesinin güncel GTİP karşılığı | §15/1; 🔎-1, 2c, 2d; C-2 · **R04-2:** 2018/4 Genelgesi (2017/20'yi değiştirir) Ç bölümü okundu: ödeme şekillerinin kalemlere dağıtımı, bedelsiz/özel takas, peşin grubu (Peşin, Vesaik Mukabili, Akreditif) ✅ (D007-37). Transfer süresi kuralı ve 2011/16–2017/20–2018/4 ilişkisi 🔎 (D007-36); kural sabitlenmez · **R04-3 (D007-39):** 2018/4'ün 2017/20'yi kısmen değiştirdiği Bakanlık duyurusuyla (05.03.2018) ✅; 2011/16'nın ödeme/transfer/valör kuralları okundu ve senaryolara bağlandı (T-01…T-17). Açık: 2011/16 kurallarının 2017/20 ve 2018/4 sonrası güncel yürürlüğü, cumartesinin iş günü sayılması, yarım gün arifeler. Kesin KKDF kararı verilmez · **R04-4 (D007-42):** 2014/22 md. 4 okundu (transfer iptali/gerçekleşmeme → KKDF ve bağlı alacakların tahsili); senaryolar I-01…I-08. Açık: iptal sonrası KKDF'nin hangi kur ve tarihle hesaplanacağı, gecikme ve ceza usulü |
| 2 | KKDF matrahı ve kur tarihi | 🟡 | Gümrükte 991 kodu ile tahsil; beyannamede döviz alış kuru (Ticaret Bakanlığı, 17.10.2014) ✅. Gözetimli malda KKDF CIF bedeli üzerinden; tevsik edilemeyen gözetim farkı üzerinden KKDF oluşmaz (GİB özelgesi E-39044742-130[Özelge]-220245, 16.02.2026; gib.gov.tr/mevzuat/kanun/436/ozelge/39032), **yalnız o somut olay için** 🟡. KKDF'nin KDV matrahına girişi (aynı özelge) 🟡 | Genel KKDF matrahı (fatura bedeli mi, CIF mi); kurun esas alınacağı tarih; maliyet mi finansman gideri mi (takip 15) | §15/1; 🔎-2a, 2b; C-3 · **R04-2 (D007-38):** döviz alış kuru ve 991 kodu ChatGPT tarafından da doğrulandı ✅; kurun kesin tarihi ve sonraki düzenlemeler 🔎 · **R04-4:** 2014/6852 BKK md. 1/1 — tescil tarihindeki gösterge niteliğindeki TCMB döviz alış kuru 🟡 (RG asıl nüshası ve sonraki değişiklik zinciri tamamlanmadı). Açık: bülten yayım günü ile geçerlilik günü ilişkisi, tescilin hafta sonu/tatilde olması, kur bulunamaması |
| 3 | Damga vergisinin KDV matrahına girmesi | ✅ | KDV GUT (GİB 2026 derlemesi s. 212, ChatGPT R02); GİB özelgesi 11.11.2016 | Alt kalem 3a 🟡: 2026 tutarı 1.605,80 TL, DVK (1) sayılı tablodaki yeri ve beyanname mi nüsha mı esası. Alt kalem 3b 🔎: pişmanlık zammı (araç kapsamı dışı, yalnız not) | §15/2; 🔎-3, 3a, 8; C-4, C-4a |
| 4 | Gümrük kuru ve yönetmelik dayanağı | 🟡 | GK md. 30: yükümlülüğün başladığı tarihte yürürlükte TCMB döviz satış kuru ✅ | GY md. 57 dayanağı; ilan ve yürürlük tarihi ayrımı; hafta sonu ve tatil kuralı (D007-27) | §15/3; 🔎-4; C-5 |
| 5 | Navlun ve sigorta dağıtımı | 🔎 | — | Çok kalemli beyannamede esas alınan dağıtım anahtarı (kıymet mi, ağırlık mı) | §15/4; D-10, D-11 |
| 6 | Bilinmeyen sigorta bedeli | 🔎 | — | İdari oran veya kabul uygulaması | §15/5 |
| 7 | Gözetim kıymeti | 🟡 | 7846 kapsamında gözetim farkı ve bu fark nedeniyle doğan vergi, resim ve harçlara isabet eden KDV indirilemez (GİB özelgeleri; 7846) ✅ | Beyan edilen kıymet gözetim kıymetinin altındaysa matraha etkisi ve ek beyan uygulaması | §15/6; D-7 |
| 8 | Ticaret politikası önlemleri | 🟡 | KDV matrahına "ithalat sırasında ödenen her türlü vergi, resim, harç ve paylar" girer (KDVK 21/b) ✅ | Damping, telafi ve korunma vergilerinin ÖTV matrahına girişi | §15/7; D-6 |
| 9 | EMY ve İGV ayrımı | 🔎 | Normal ithalatta (korunma önlemi niteliği taşımayan) İGV nedeniyle ödenen KDV genel şartlarla indirilebilir (özelge 39032; 2024 tarihli İGV özelgesi) 🟡 | Güncel İthalat Rejimi Kararı'nda İGV ile EMY'nin ayrımı ve araçtaki adlandırma | §15/8; 🔎-7a |
| 10 | Maktu ve asgari maktu ÖTV | 🔎 | Birleşim mekanizması tasarlandı (D007-30) | Liste bazında matrah uygulaması; tarife cetvelindeki gösterim; alt kalem 10a: ÖTV (I) teminatının çözülmesi ve muhasebesi (KDVK 21/ç matraha girişi ✅, 7555) | §15/9; 🔎-9, 10 |
| 11 | 7846 sayılı Karar ve YMM raporu | 🟡 | Kapsam: normal ithalatta KKDF ve İGV nedeniyle ödenen KDV genel şartlarla indirilebilir; gözetim farkı ve buna bağlı vergi ve harçlara isabet eden KDV indirilemez (özelge 39032, somut olay korunarak). 2.600.000 TL bildirim ve Özel Amaçlı YMM Raporu sınırı (57 Seri KDV GUT, KDV Sirküleri/71) ✅ | "İthalat bedeli"nin tanımı (toplam mı, kapsamdaki mi); araçta bilgi notunun metni | §15/10; 🔎-7, 7a, 7b; C-6, C-7 |
| 12 | Kur farklarının KDV matrahı | 🟡 | KDVK 21/c: tescile kadar mal bedeli üzerinden hesaplanan kur farkı matraha girer ✅ | Hesaplama biçimi; peşin ödemede ödeme kuru tescil kurundan yüksekse (negatif fark) eklenmeyeceği yönündeki görüş (GS043'te aktarılan 2017/20 Genelge) teyit edilecek | §15/11 |
| 13 | Beyanname yuvarlama kuralları | 🔎 | — | Kalem bazında yuvarlama ve dağıtımın BİLGE uygulaması (D007-26 ile uyum) | §15/12; 🔎-5; D-12 |
| 14 | Gümrük kıymeti düzeltmeleri | 🔎 | — | GK md. 27–28 ve Gümrük Yönetmeliği'ndeki güncel madde numaraları; eklenecek ve indirilecek unsurlar | §15/13 |
| 15 | VUK ve TMS 2 maliyet ayrımı | 🟡 | §13 tablosu; VUK 262 (7338 sonrası) metni birincil kaynaktan okundu (GİB, 12.12.2026) ✅; c, ç bentleri ve emtia istisnası D007-32…34 ile işlendi | §13'teki 🔎 ve 🟡 satırlar: KKDF, satıcı borcu kur farkı, akreditif masrafları, tescil sonrası depolama, damga | §15 dışı (R01 E/D007-29); 🔎-6, 11 |
| 16 | Emtia ithalinde ÖTV, indirilemeyen KDV, BSMV ve KKDF'nin VUK sınıflandırması (D007-34) | 🔎 | VUK 262 son fıkralardan biri: seçim hakkı "(emtia hariç)" diğer iktisadi kıymetlere tanınmış (GİB, md. 262) ✅ | Emtiada her vergi için ayrı dayanak: genel maliyet ilkesi (262 ana fıkra) mı, ayrı hüküm veya GİB görüşü mü; KKDF'de §13 M-9 tartışması; BSMV'de ithalat finansmanı ile ilişki | Yeni (R04) · **R04-4:** 262 ve 274 birlikte değerlendirilecek; emtiada seçim sunulmaz kararı korundu; her verginin özel hükmü doğrulanmadan nihai sınıflandırma yok (F-22…F-26) |
| 17 | Satıcı vade farkının VUK 262/c kapsamı (D007-32 ek şartı) | 🔎 | — | 262/c "kredilere ait faiz giderleri" lafzı satıcı vade farkını kapsar mı; mal bedeli mi finansman gideri mi (GİB görüşleri) | Yeni (R04-2) · R04-3: D007-40'ta da açık bırakıldı (F-12) |

**Statüye göre:**
- ✅ Doğrulanmış (1): 3.
- 🟡 Kısmen doğrulanmış (8): 2, 4, 7, 8, 11, 12, 15 ve alt kalem 3a.
- 🔎 Açık araştırma (10): 1, 5, 6, 9, 10, 13, 14, 16 (R04), 17 (R04-2) ve alt kalem 3b.

**Denetim dosyasına eklenen kaynak (R02 §1.4):** GİB özelgesi, gib.gov.tr/mevzuat/kanun/436/ozelge/39032. Claude bu sayfayı doğrudan açamadı; aynı içerik E-39044742-130[Özelge]-220245, 16.02.2026 sayılı özelge olarak alomaliye ve muhasebenews aktarımlarıyla okundu. Özelgenin hükmü somut olay kapsamında tutulur; genel KKDF matrahı araştırması (takip 2) kapanmaz.

## 11. Uygulama sırası (onaydan sonra) · R03'e göre yeniden sıralandı

0. **Hazırlık (yapıldı, canlıya dokunmadan):** test vektörleri, Python ikizi, regresyon testi, sayı biçimi testleri (`taslak/ithalat-2.0-regresyon` dalı).
1. **İlk geliştirme aşaması · URL'deki hassas verilerin kaldırılması (D007-28, N-21, F-3).** Motordan bağımsız, düşük riskli ve hemen yararlı olduğu için öne alındı. Kapsam §14.2'deki üç aktarım zinciri:
   - kıymet → ithalat (`#cif`),
   - ithalat → kâr marjı (`#maliyet`),
   - çeki listesi → taşıma (`#kg`, `#m3`).
   Aktarım sekme içi `sessionStorage` ile yapılır ve alındığı anda silinir. Eski bağlantılar bir geçiş süresi boyunca okunur, okunduktan sonra adres satırından temizlenir (`history.replaceState`).
   R-06 ve R-07 yeni aktarımla yeniden yazılır. Kullanıcı onayıyla küçük bir yayın olarak çıkar.
2. 🔎 takip kalemlerinin kapanması (ChatGPT, §10) ve Serdar Bey'in nihai onayı.
3. Serdar Bey onayı: kapsam, dört sonuç, modlar, KKDF gösterimi, sınıflandırma seçimleri (§13).
4. Motorun ayrılması; R-01…R-05 yeşil olmalı. Canlı davranış değişmez.
5. Ortak sayı ayrıştırıcı (D007-15/16, §15). Bu adım bütün araçları etkiler (§14.1); ayrı yayın olur, 52 aracın regresyonuyla birlikte.
6. D007-13…22 düzeltmeleri (N-01…N-08); küçük yayın, kullanıcı onayıyla.
7. Parametre dosyası (tarihli) + damga + KKDF tahmini + 7846 satırı + KDVK 21/ç (N-12…N-17, N-20).
8. Profesyonel mod: kalem tablosu, çoklu döviz, dağıtım (Hamilton), maktu birleşim türleri, önlemler, dört kur ve kur kaydı (N-09…N-11, N-18a–d, N-26, N-27a–d).
9. Dört sonuç + mutabakat + Excel/PDF + test vektörü karşılaştırması (N-19, N-24, N-25, F-2).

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
| `araclar/ithalat_vektorler.json` | Ortak test vektörleri: `regresyon` R-01…R-05 (doğrulanmış ve korunacak davranış). R02 sonrası `bilinen_hatali` bölümü kaldırıldı |
| `araclar/ithalat_ikiz.py` | Bugünkü motorun Python ikizi. Sayfadaki JS ile satır satır aynı formüller ve `HM.sayi` taklidi. Vektörleri bağımsız hesaplar |
| `araclar/ithalat_regresyon.js` | Aynı vektörleri yerel sitedeki araca girer (R-01…R-07); `#cif` aktarımı ve kâr marjı bağlantısı dahil |

**Sonuç (06.12.2026):**
- Python ikizi: R-01…R-05 tamam (R02 sonrası yeniden çalıştırıldı).
- Playwright: R-01…R-07 tamam; R-06 ve R-07 aktarım yolundan bağımsız sürümle.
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
| M-6 | ÖTV, indirilemeyen kısım | Duran varlıkta maliyet veya gider seçimi (262 son fıkra); **emtiada seçim yok**, sınıflandırma takip 16 | Maliyet (geri alınamayan) | Kıymet türüne göre (D007-34); emtiada "doğrulama bekliyor" | 🔎-16 |
| M-6a | ÖTV, ileride indirilecek veya iade alınacak kısım; (I) listesinde teminat (KDVK 21/ç) | Maliyete girmez (alacak veya teminat) | Girmez (geri alınabilen) | Ayrı satır; nakitte görünür | 🔎-9 |
| M-7 | İndirilebilir ithalat KDV'si | Girmez (KDVK 58) | Girmez | Nakitte görünür, stokta yok | ✅ |
| M-8 | İndirilemeyen KDV (7846, KDVK 30) | Duran varlıkta **maliyet veya gider** seçimi (262 son fıkra; GİB); **emtiada seçim yok** ("emtia hariç"), sınıflandırma takip 16 | Maliyet (geri alınamayan vergi) | Duran varlıkta kullanıcı seçer (D007-29); emtiada "doğrulama bekliyor" (D007-34); iki görünüm arasındaki fark satırı | ⚖️ |
| M-9 | KKDF | Duran varlıkta maliyet veya gider seçimi (262 son fıkra). Emtiada seçim yok; 🔎 ithalata bağlı fon olarak maliyet görüşü ile vadeli ithalatın finansman maliyeti görüşü birlikte var (takip 16) | 🔎 Geri alınamayan ithalat yükü (maliyet) mi, finansman unsuru (par. 18, gider) mi | Kıymet türüne göre; emtiada "doğrulama bekliyor" | 🔎-11, 🔎-16 |
| M-10 | Kur farkı, stoklara girişe kadar (kredi kaynaklı) | Maliyet (262/c, zorunlu): emtiada stoklara girdiği tarihe kadar, diğer kıymetlerde envantere alındığı hesap döneminin sonuna kadar | Kâr veya zarar (TMS 21) | VUK'ta stok, TMS 2'de dönem; fark satırı | ✅ |
| M-10a | Kur farkı, satıcıya olan döviz borcundan (kredi değil) | 🔎 262/c lafzı "kredilere ait"; 7338 öncesi GİB görüşü stoktaki emtiaya ilişkin kur farkının gider veya maliyet yazılabileceği yönünde (2012 özelgesi) | Kâr veya zarar | Seçimle; varsayılan yok | 🔎-11 |
| M-11 | Kur farkı ve faiz, stoklara girişten sonra (diğer kıymette envantere alındığı hesap döneminin sonundan sonra; D007-40) | **Maliyet veya gider, mükellef seçimi** (262/c parantez içi hüküm; D007-32) | Kâr veya zarar | Seçim raporda yazar, varsayılan yok; "gider" seçilirse dönem gideri ve ekonomik maliyette (4) görünür | ✅ seçim |
| M-12a | Banka kredisi faizi (ithalat finansmanı) | Emtiada stoklara girişe, diğer kıymette envantere alındığı hesap döneminin sonuna kadar maliyet (262/c, zorunlu; dönem D-14, 31 Aralık sabit değil); sonrası **maliyet veya gider seçimi** (D007-32) | Faiz gideri (par. 18) | VUK–TMS fark satırı; seçim raporda | ✅ seçim |
| M-12b | Satıcı vade farkı (vadeli satış bedeline eklenen) | 🔎 262/c "kredilere ait faiz giderleri" lafzının satıcı vade farkını kapsayıp kapsamadığı ayrıca doğrulanacak (R04-2 ek şartı); mal bedelinin parçası mı, finansman gideri mi | Finansman unsuru ise faiz gideri (par. 18); değilse maliyet | Kredi faiziyle aynı sınıfa **otomatik konmaz**; ayrı alan, "mevzuat doğrulaması bekliyor" | 🔎-17 |
| M-13 | Akreditif açılış, teyit ve banka komisyonları | 🟡 Komisyon niteliğindekiler maliyet (262/b); faiz ve iskonto niteliğindekiler gider | Doğrudan işlem maliyeti → maliyet; finansman niteliği → gider | Masraf türüne göre iki ayrı alan | 🔎-11 |
| M-14 | Gümrükleme sonrası depoya nakliye | Maliyet (262/a nakliye) | Maliyet (mevcut konuma getirme) | Stok maliyeti | ✅ |
| M-15 | Depolama ve sigorta: tescil ile stoklara giriş arası / stoklara girişten sonra | **Stoklara giriş tarihine kadar maliyet** (262/ç, zorunlu); sonrası gider (D007-33) | Gider (par. 16/b, üretim gerektirmedikçe) | Tescil tarihi ve stoklara giriş tarihi ayrı alan; girişe kadarki kısım VUK stok maliyetinde; TMS görünümünde dönem gideri; fark satırı | ✅ |
| M-16 | Gözetim kıymeti farkı (D-7) | Ödenmiş bedel değil; yalnız vergilerin matrahını büyütür | Aynı | Uyarı; mal bedeline eklenmez | ✅ |
| M-17 | BSMV (ithalat finansmanı ve ödeme işlemlerinde) | Duran varlıkta maliyet veya gider seçimi (262 son fıkra); emtiada seçim yok, sınıflandırma takip 16 (D007-34) | 🔎 Finansman unsuru ise gider (par. 18) | Kıymet türüne göre; emtiada "doğrulama bekliyor" | 🔎-16 |

**Sonuç:**
- Stok maliyeti tek bir sayı değil; VUK ve TMS 2 görünümleri ayrı hesaplanır.
- 🔎 ve "seçim" satırları için araç varsayım yapmaz, seçimi raporda yazar.
- N-17 ve N-19 bu tabloya göre yeniden yazıldı (§9.2).
- **R04 (D007-32…34):** VUK md. 262 metni GİB'den okundu (7338 sayılı Kanunla değişik, yürürlük 26.10.2021). Kıymet türü (emtia / duran varlık) ve stoklara giriş tarihi zorunlu girdiler oldu; M-6, M-8, M-9, M-10, M-11, M-12, M-15 güncellendi, M-17 eklendi. Kaynak: gib.gov.tr/mevzuat/kanun/434/madde/7159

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

**R04 (D007-35, 12.12.2026):**
- Python ikizi 12 doğru veriyordu; fark 6 vektörde ve hepsi Arapça-Hint/Farsça rakam: Python'un Unicode `\d`'si ve `float()` bu rakamları okuyor, JavaScript `\d` ve `parseFloat` okumuyor. İkiz ASCII kipine alındı (ayrıca `parseFloat("Infinity")` davranışı). `araclar/sayi_parite_testi.py`: **25/25 vektörde JS = Python.**
- Rapor iki ölçütle: kasıta göre ve `beklenen_2_0`'a göre (negatif tutar, hatalı ve belirsiz girişler sayısal eşitlikle değil beklenen doğrulama sonucuyla karşılaştırılır).
- N-04 ile tutarlılık (öneri, ChatGPT/Serdar Bey onayına): TR `1,500` belirsiz; `belirsiz` beklenen vektörlerde kasıt null (3 vektör). Yeni sonuç: kasıta göre 10 doğru, 15 yanlış; 2.0 hedefine göre 7 uygun, 18 uygun değil (iki motor aynı).
- Kapsam: `HM.sayi` kullanan 52 araç (§14.1); 2.0 ayrıştırıcısı ortak fonksiyonda değişeceği için hepsi N-31 ve 54 araçlık hesap testiyle (`araclar/hesap_testleri.js`) birlikte doğrulanır.

### 15.1 Alan türüne göre ondalık kuralları (D007-35 ek şartı, R04-2; öneri, ChatGPT/Serdar Bey onayına)

| Alan | Kural | Örnek (TR) | Kural dışı → 2.0 |
|---|---|---|---|
| Tutar | ≥ 0; en çok 2 ondalık; ₺ $ € simgesi kabul | `₺1.250,00` → 1250 · `0` → 0 | `1.250,555` hata · `-1.000` hata (negatif tutar) |
| Kur | > 0; en çok 6 ondalık (TCMB 4) | `51,0188` → 51,0188 · `51,018845` → 51,018845 | `0` hata · `51.0188` belirsiz, onay |
| Vergi oranı (D007-41) | ≥ 0; en çok 4 ondalık; `%` kabul; **genel %100 üst sınırı yok** (oranın tarifeye uygunluğu ayrı denetlenir) | `%18` → 18 · `120` → 120 · `%220` → 220 | `-5` hata |
| Ödeme payı (D007-41) | 0–100; en çok 4 ondalık; `%` kabul; paylar toplamı ≤ 100 | `%33,3` → 33,3 | `120` hata · `100,01` hata |
| Miktar (D007-41) | > 0; kural ölçü biriminden: adet, çift, takım → tam sayı; kg, m, m², m³, l → kesirli, en çok 3 ondalık; birim seçilmeden okunmaz | kg `0,005` · m `12,75` · l `0,5` · adet `1.250` | kg `1,2345` hata · adet `2,5` hata · çift `0,5` hata · birimsiz `12,5` hata |

Ortak ilkeler: belirsiz girdide okunan değer gösterilir ve kullanıcı açıkça onaylamadan hesapta kullanılmaz; Arapça-Hint (U+0660–0669) ve Farsça (U+06F0–06F9) rakamlar ile ٬ ٫ ayırıcıları yeni motorda okunur; kural dışı girdi hiçbir alanda sessizce sayıya çevrilmez. Vektörler: `sayi_bicim_vektorleri.json` (48 vektör; 23'ü alan vektörü, `alan`/`birim` alanlarıyla; 9e10efc). Bugünkü motor alan kuralı gereken girdileri sessizce sayıya çeviriyor (ör. `1.250,555`, ödeme payı `120`, `-5`, adet `2,5`, kur `0`).

Raporlama (D007-41): **eşlik** (canlı JavaScript = Python ikizi) ile **doğru sonuç** (resmî örnek, kanun kuralı veya onaylı 2.0 hedefi) ayrı sayılır; eşlik doğruluk yerine kullanılmaz. Bugün: eşlik 48/48, doğru sonuç 17/48 (bugünkü motor, 2.0 hedefine göre). Özet tablo: `python3 araclar/regresyon_ozeti.py`.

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
| 0 | R02 düzeltmelerini birleştir | ✅ R02 metni 01:50'de ulaştı; D007-23…28, mevzuat sonuçları (C-2, C-3, C-4a), dört kur, Hamilton, kur kaydı ve 15 takip kalemi işlendi; ayrıntı §16.1 | §2–§11 |
| — | D007-29 | ✅ İndirilemeyen KDV için sınıflandırma seçimi ve iki görünüm; N-17 yeniden yazıldı | §2, §7, §9.2, §13 M-8 |
| — | D007-30 | ✅ Birleşim türleri (`toplam`/`buyuk`/`azami`); N-18 dört teste ayrıldı; 🔎-10 eklendi | §2, §9.2, §10 |
| — | D007-31 | ✅ Eşitsizlik kaldırıldı, mutabakat testi kondu; ödeme kuru hem büyük hem küçük senaryolarla | §2, §9.2 |
| 1 | VUK–TMS 2 tablosu | ✅ 17 unsur; 6'sı 🟡 veya 🔎 | §13 |
| 2 | HM.sayi envanteri | ✅ 52 araç; 2 farklı ayrıştırma yolu; sessiz 0 riski | §14.1 |
| 3 | TR/EN/AR/FA testleri | ✅ 25 vektör; bugün 9 doğru, 16 yanlış | §15 |
| 4 | D007-13…31 tek tablo | ✅ | §2 |
| 5 | Açık mevzuat başlıkları | ✅ R02 §5'e göre 15 takip kalemi; paket §15'in 13 başlığı ve önceki 🔎 kodları eşlendi; statüler ayrı (1 doğrulanmış, 8 kısmen, 8 açık, alt kalemler dahil) | §10 |
| 6 | URL'deki verilerin kaldırılması ilk aşamaya | ✅ §11 adım 1; üç zincir | §11, §14.2 |

Canlı hesap motoru, ortak `HM.sayi` ve site sayfaları değişmedi.

### 16.1 R02 birleştirme özeti (06.12.2026, 01:50 sonrası)

| R02 maddesi | Yapılan | Yer |
|---|---|---|
| §1.1 Damga vergisi KDV matrahında | C-4a kapatıldı (✅); takip 3 ✅ | §3, §10 |
| §1.2 KKDF tahsilatı ve kur | Ticaret Bakanlığı açıklaması Claude tarafından da okundu: 991 kodu, döviz alış kuru. KKDF kuru ayrı parametre; tarih 🔎 | §3 C-3, §5, §10/2 |
| §1.3 Mülga genelge | 2009/110'un mülga olduğu Bakanlık listesinde doğrulandı; C-2 düzeltildi; zincir 2011/5 → 2011/16 → 2017/20 araştırmaya alındı | §3 C-2, §10/1 |
| §1.4 Özelge 39032 | Denetim dosyasına (plan §10) eklendi; somut olay kapsamı korundu; genel KKDF matrahı açık | §10/2, 9, 11 |
| §2 D007-23…28 | Altısı da kabul. D007-23 ve D007-26 Claude'un önceki ifadelerini düzeltiyor (genel %100 tavanı; yuvarlama yönü) | §2, §4, §5, §7, §9.2 |
| §4 Dört kur türü | Gümrük, KKDF, ödeme, muhasebe; kur kaydı ilan ve yürürlük tarihli | §4 D-4, §5 |
| §5 15 takip kalemi | Paket §15'in 13 başlığının tamamı ve önceki 🔎 kodları eşlendi; statüler ayrı | §10 |
| §6 Bilinen hataları koruyan regresyon yok | H-15/16 vektörleri ve ikizdeki doğrulama kaldırıldı; R-06/R-07 aktarım yolundan bağımsız; R-01…R-07 yeniden çalıştırıldı, hepsi tamam | §9.1, §12.2, `taslak/ithalat-2.0-regresyon` |
| §6 URL ilk aşamada | §11 adım 1 (D007-28) | §11 |
| §7 LinkedIn | Onaylı metin ve 07.12.2026 09:30 planı değişmedi | — |

Yeni testler: N-24, N-25, N-26, N-27a–d. Güncellenen testler: N-02, N-09, R-06, R-07.
Canlı hesap motoru, ortak `HM.sayi` ve site sayfaları değişmedi.

### 16.2 R04 değişiklik özeti (12.12.2026)

| R04 maddesi | Değerlendirme | Yapılan | Yer |
|---|---|---|---|
| Python ikizi, R-01…R-05 | ChatGPT çalıştırdı, tamamı başarılı; Claude da yeniden çalıştırdı (tamam) | — | §12.2 |
| D007-32 (262/c) | Kabul. GİB metni: girişten sonraki faiz ve kur farkında mükellef serbest | M-11, M-12 seçim; N-28 | §2, §13, §9.2 |
| D007-33 (262/ç) | Kabul. Sınır stoklara giriş tarihi; tescil tarihinden ayrı alan | M-15; N-29 | §2, §13, §9.2 |
| D007-34 (emtia istisnası) | Kabul. Seçim hakkı emtiayı kapsamıyor; D007-29'daki genel seçim yalnız duran varlıkta | Kıymet türü zorunlu; M-6, M-8, M-9, M-17; takip 16; N-17, N-30 | §2, §10, §13, §9.2 |
| D007-35 (sayı ayrıştırıcı) | Kabul; kök neden Claude tarafından doğrulandı (Unicode rakam) | İkiz ASCII; eşlik testi 25/25; iki ölçütlü rapor; N-04 önerisi; N-31 | §15, §9.2, `taslak/ithalat-2.0-regresyon` 89975dd |

Canlı hesap motoru, ortak `HM.sayi` ve site sayfaları değişmedi. Diğer mevzuat araştırmaları (§10) ChatGPT denetiminde.

### 16.3 R04 ikinci aşama özeti (12.12.2026)

| Madde | Yapılan | Yer |
|---|---|---|
| D007-32 ek şartı | M-12 ikiye ayrıldı: M-12a banka kredisi faizi (seçim), M-12b satıcı vade farkı (🔎, otomatik sınıflandırma yok); takip 17 | §2, §10, §13 |
| D007-33 ek şartı | D-13 tahmini/gerçekleşen modları; tahmini modda eksik stoklara giriş tarihi hesabı engellemez; N-29 güncellendi | §2, §4, §9.2 |
| D007-35 ek şartı | N-04 prensip kabulü; alan türüne göre ondalık kuralları (öneri, §15.1); açık onay; Arapça/Farsça rakam; sessiz dönüşüm yok; 13 alan vektörü, eşlik 38/38 | §2, §9.2, §15.1, 3b61a76 |
| D007-36 | KKDF ödeme koşulları ayrı girdiler; transfer süresi kuralı sabitlenmedi; N-32 | §2, §9.2, §10/1 |
| D007-37 | 2018/4 Ek-1 Örnek 1 ve 2 resmî regresyon R-K1/R-K2 (taslak referans dağıtımla tamam); N-15, N-33 | §2, §9.2, §10/1, 3b61a76 |
| D007-38 | KKDF kuru: döviz alış kuru ve 991 ✅; tarih 🔎; araç kur tarihini sorar | §2, §10/2 |

Açık mevzuat maddeleri kapatılmadı (takip 1, 2, 16, 17 dahil). Canlı hesap motoru ve ortak `HM.sayi` değişmedi.

### 16.4 R04 üçüncü aşama özeti (12.12.2026)

| Madde | Yapılan | Yer |
|---|---|---|
| D007-39 | 2018/4 → 2017/20 değişikliği Bakanlık duyurusuyla ✅; 2011/16 ödeme/transfer/valör kuralları 17 senaryo (T-01…T-17), kesin karar 0; cumartesi yorumu 🔎 | §2, §9.2 N-34, §10/1, 9e10efc |
| D007-40 | 262/c tarih sınırları emtia / diğer kıymet ayrımıyla; hesap dönemi parametresi D-14 (özel dönem, 31 Aralık sabit değil); 15 senaryo (F-01…F-15) | §2, §4, §9.2 N-35, §13 M-11/M-12a, 9e10efc |
| D007-41 | Vergi oranı ile ödeme payı ayrı alan; miktar ölçü birimine göre; eşlik ve doğru sonuç ayrı rapor (48/48 · 17/48) | §2, §9.2 N-36, §15.1, 9e10efc |

Takip: ✅1 / 🟡8 / 🔎10 (değişmedi). Açık mevzuat maddeleri kapatılmadı (1, 2, 16, 17 dahil). Canlı hesap motoru ve ortak `HM.sayi` değişmedi.

### 16.5 R04 dördüncü aşama özeti (12.12.2026)

| Madde | Yapılan | Yer |
|---|---|---|
| D007-38 | 2014/6852 BKK md. 1/1: tescil tarihli TCMB gösterge döviz alış kuru; araç kur önerir (D-15), yayım/geçerlilik ayrı, tatil ve kur yokluğunda otomatik geçiş yok; K-01…K-08 | §2, §4, §9.2 N-37, §10/2 (🟡 kalır), a23e673 |
| D007-40 ek şartı | VUK 174 doğrulandı; kıst hesap dönemi; sınır günü dahil uygulama yorumu kabul; F-16…F-21 | §2, §4 D-14, §9.2 N-38, a23e673 |
| D007-34 | 262 ve 274 birlikte; emtiada dört vergide seçim yok, nihai sınıflandırma bekliyor; F-22…F-26 | §2, §10/16 (🔎 kalır), a23e673 |
| D007-42 | 2014/22 md. 4: transfer iptali/gerçekleşmeme; ilk ve sonraki durum ayrı; yeniden değerlendirme uyarısı; gecikme/ceza yok; I-01…I-08 | §2, §9.2 N-39, §10/1, a23e673 |

Takip kodları ve sayıları korundu: ✅1 / 🟡8 / 🔎10. Açık mevzuat maddeleri kapatılmadı. Canlı hesap motoru ve ortak `HM.sayi` değişmedi.

