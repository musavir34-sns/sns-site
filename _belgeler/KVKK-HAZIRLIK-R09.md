# SNS-KV-001 devamı · Metricool çerez araştırması ve KVKK metni hazırlığı (R09 madde 6)

> ⚠ **Bu taslağın yerini `KVKK-HAZIRLIK-R10.md` aldı (R10).** Buradaki "IP adresini yalnızca ülke tespiti… için işler" önerisi de eksikti: sağlayıcı koşulları IP'nin en çok 36 saat tanımlanabilir tutulduğunu yazıyor.
> Tarih: 19.12.2026 · Durum: **taslak, onay bekliyor.** Yayındaki hukuki metinler değiştirilmedi.
> Kapsam: O-1, O-2, O-3 (R07 raporu) ve Metricool çerez araştırması. Metinler `kvkk-ve-cerezler` (TR) ve `en/ar/fa/privacy` sayfaları için.

## 1. Metricool çerez araştırması — sonuç

**Sağlayıcı beyanı:** Metricool'un hukuki koşulları ve gizlilik politikası, web sitesi izleyicisinin çerez, localStorage veya sessionStorage kurmadığını, okumadığını ve kullanmadığını, kalıcı ziyaretçi tanımlayıcısı atamadığını yazıyor. Yardım sayfası da izleyicinin çerez kullanmadığını, ülke bilgisini IP adresinden çıkardığını belirtiyor.
Kaynaklar: metricool.com/legal-terms (§2.3 Analytics Service), metricool.com/privacy-policy, help.metricool.com (bağlantı kurma makalesi).

**Canlı ölçüm (19.12.2026, yerleşik tarayıcı, `/hakkimizda/`, 6 sn bekleme):**

| Ölçüt | Sonuç |
|---|---|
| `document.cookie` | boş (0 çerez) |
| localStorage | boş |
| sessionStorage | yalnız `sns-lg` (sitenin kendi logo animasyonu) |
| Bağlanan alan adları | `snsdanismanlik.com.tr`, `tracker.metricool.com` (be.js + c3po.jpg ölçüm pikseli), `static.cloudflareinsights.com`, `cloudflareinsights.com` |

Sonuç: Metricool sitede çerez veya tarayıcı deposu kullanmıyor; yayındaki "çerez kullanmaz, cihazınıza bilgi kaydetmez, tekil tanımlayıcı atamaz" ifadesi sağlayıcı beyanı ve ölçümle uyumlu.
**Doğrulanamayan tek ifade:** "IP adresini saklamaz". Metricool'un birincil metinlerinde IP'nin saklanmadığına dair açık bir cümle bulunamadı (yalnız ülke tespiti için kullanıldığı yazıyor). Öneri: "IP adresini yalnız ülke tespiti ve aynı gün mükerrer sayımı önlemek için işler" gibi sağlayıcı metnine dayanan bir ifade (aşağıda §3, O-4a).
Not: bu ölçüm sitede 1 sayfa görüntülemesi olarak Metricool'a yansımış olabilir.

## 2. Sitenin kendi kullandığı tarayıcı depoları (envanter, kaynak koddan)

| Anahtar | Tür | Ne için | Süre | Sunucuya gider mi |
|---|---|---|---|---|
| `sns-lg` | sessionStorage | Logo açılış animasyonunu oturumda bir kez göstermek | Sekme kapanınca silinir | Hayır |
| `hm-aktar` | sessionStorage | Bir hesaplama aracındaki girişleri, kullanıcı tıkladığında diğer araca taşımak | Sekme kapanınca silinir | Hayır |
| `kur-kapat` | localStorage | "Uygulama olarak yükle" önerisini kapatan kullanıcıya bir süre tekrar göstermemek (zaman damgası) | Süre dolana / silinene kadar | Hayır |
| `sns-ihracat-belge-v1` | localStorage | İhracat belgeleri aracında kullanıcının girdiği taslağı cihazında saklamak | Kullanıcı silene kadar | Hayır |
| `sns-sayma` | localStorage | Yalnız site sahibinin `?sayma=1` bağlantısıyla kendi ziyaretlerini ölçümden çıkarması | Silinene kadar | Hayır |
| Service Worker önbelleği | Cache Storage | Hesaplama Merkezi sayfalarının çevrimdışı/hızlı açılması (`/hesaplama-merkezi/` kapsamı) | Tarayıcı yönetir | Hayır |

Hiçbiri izleme, profil veya reklam amaçlı değil; hepsi kullanıcının istediği işlevi sağlamak için. Yayındaki "çerez ya da benzeri teknolojiler kullanmamaktadır" cümlesi izleme amacıyla sınırlı okunursa doğru, ama işlevsel depolama hiç anılmadığı için eksik (O-1).

## 3. Önerilen metin değişiklikleri (TR) — onaya

**O-1 · Yeni paragraf, "Çerez Politikası" başlığının sonuna:**
> **Cihazınızda saklanan işlevsel bilgiler.** Bazı sayfalar, yalnızca sizin kullandığınız işlevleri çalıştırmak için tarayıcınızın yerel depolama alanını (localStorage, sessionStorage) kullanır: hesaplama aracından diğerine aktardığınız girişler (sekme kapanınca silinir), ihracat belgeleri aracındaki taslağınız (siz silene kadar cihazınızda kalır), "uygulama olarak yükle" önerisini kapattığınız bilgisi ve logo animasyonunun bir kez gösterildiği bilgisi. Hesaplama Merkezi sayfaları daha hızlı açılması için tarayıcı önbelleğinde tutulabilir. Bu bilgiler sunucumuza veya üçüncü taraflara gönderilmez, sizi tanımlamak veya izlemek için kullanılmaz; tarayıcı ayarlarınızdan site verilerini silerek kaldırabilirsiniz.

**O-2 · "Üçüncü taraf hizmetler" listesine iki madde:**
> - **GitHub Pages** – sitenin barındırılması. Barındırma hizmeti, sayfaların size iletilmesi için IP adresi gibi bağlantı verilerini kendi güvenlik ve işletim kayıtlarında işleyebilir.
> - **Microsoft Forms** – Okuyucu soruları formu. Form Microsoft'un sitesinde açılır; ad veya e-posta istenmez.

**O-3 · EN metin, tekil/çoğul:** "only the cookieless measurement tool listed below is used" → "only the cookieless measurement tools listed below are used". FA metinde de tekil: "ابزار سنجش بدون کوکی" → "ابزارهای سنجش بدون کوکی". AR metinde de tekil: "أداة القياس المذكورة أدناه التي" → "أدوات القياس المذكورة أدناه التي" (fiil uyumu çeviri denetiminde kontrol edilecek).

**O-4a · Metricool satırında (TR/EN/AR/FA):** "ve IP adresini saklamaz" → "IP adresini yalnızca ülke tespiti ve aynı gün içinde mükerrer sayımı önlemek için işler" (sağlayıcı metnine dayanır; ChatGPT hukuki ifade denetimi önerilir).

**Tarih:** değişiklik yayımlanırsa "Son güncelleme" tarihi yayın günü olarak güncellenir.

## 4. Uygulama planı (onaydan sonra)

1. Ayrı dal; TR metni → EN → AR/FA çevirileri (Serdar Bey'e Türkçe karşılıklarıyla).
2. 119 sayfada harici istek denetimi (yeni istek eklenmemeli), axe ve gizlilik testi.
3. ChatGPT hukuki ifade denetimi → Serdar Bey onayı → yayın.

## 5. Ayrıca not edilen

- `/gizlilik/` adresi 404 veriyor (TR metin `/kvkk-ve-cerezler/` altında). Sitede bu adrese bağlantı yoksa sorun değil; tarama sırasında rastlandı, kırık iç bağlantı denetiminde ayrıca bakılacak.
- Cloudflare Web Analytics beacon'ı (sitenin kendi HTML'inde, token ile) yüklü; KVKK metninde zaten anılıyor.
