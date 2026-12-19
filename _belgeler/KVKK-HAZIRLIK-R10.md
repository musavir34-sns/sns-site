# SNS-KV-001 · KVKK ve çerez metinleri, dört dilde revize taslak (R10 madde 5)

> Tarih: 19.12.2026 · Durum: **taslak, onay bekliyor; yayındaki metinler değişmedi.** R09 taslağının (`KVKK-HAZIRLIK-R09.md`) yerini alır.
> Sayfalar: `/kvkk-ve-cerezler/` (TR), `/en/privacy/`, `/ar/privacy/`, `/fa/privacy/`.
> R10 talimatı: Metricool'un işlediği veri kategorileri sağlayıcı koşullarına uygun açıklanacak; "IP saklamaz" ifadesi kullanılmayacak; tarayıcı depolama anahtarlarının amacı ve saklama süresi koddan yeniden doğrulanacak.

## 1. Doğrulama

### 1.1 Metricool: sağlayıcı koşulları (metricool.com/legal-terms, Website Tracker bölümü, 18.12.2026 kopyası)

- **İşlenen veriler:** IP adresi; istenen sayfa adresi (URL); varsa yönlendiren (referrer) bilgisi; tarayıcı penceresi / görüntü alanı boyutu.
- **Amaçlar:**
  - ziyaret ve sayfa görüntülemelerini kaydedip toplamak;
  - ziyaretin yaklaşık ülke ve bölgesini belirlemek;
  - aynı ziyaretçinin aynı rapor günü içinde mükerrer sayılmasını önlemek.
- **Çerez ve tanımlayıcı:** Çerez, localStorage ve sessionStorage kurulmaz, okunmaz, kullanılmaz; kalıcı ziyaretçi tanımlayıcısı atanmaz.
- **IP saklama:** IP adresi toplandığı andan itibaren en çok 36 saat tanımlanabilir biçimde tutulur; sonra silinir veya geri döndürülemez biçimde anonimleştirilir. Yayındaki "IP adresini saklamaz" ifadesi bu nedenle **yanlış**; taslakta kaldırıldı.
- **Alt işleyenler:** Amazon Web Services EMEA SARL (Lüksemburg; barındırma ve istek işleme), STR Sistemas y Desarrollos en Internet S.L. (İspanya; sunucu yönetimi). Veri merkezi bölgesi belirtilmemiş.
- **Müşteri yükümlülüğü:** URL ve sorgu parametrelerinde doğrudan tanımlayıcı veya hassas veri bulunmamalı; ziyaretçi bilgilendirilmeli. Hesaplama araçlarında tutarlar 11.12.2026'dan beri URL'ye yazılmıyor (SNS-D007-28).

### 1.2 Metricool: canlı istek (19.12.2026, yerleşik tarayıcı)

- `tracker.metricool.com/c3po.jpg` isteğinin parametreleri:
  - `hash` (site kimliği);
  - `u` (sayfa adresi);
  - `bw`, `bh` (pencere boyutu);
  - `ref` (site içi geçişte önceki sayfa; doğrudan girişte yok).
- İstek doğası gereği IP adresi ve tarayıcı bilgisi de iletilir.
- Çerez 0; localStorage / sessionStorage'a Metricool yazmıyor.
- Sağlayıcının listesiyle uyumlu.

### 1.3 Sitenin tarayıcı depoları (kaynak koddan yeniden doğrulandı)

| Anahtar | Tür | Amaç | Saklama (koddan) | Kaynak |
|---|---|---|---|---|
| `hm-aktar` | sessionStorage | Kullanıcı "diğer araçta hesapla" bağlantısına tıklayınca girdileri hedef araca taşımak | Hedef sayfa açılınca hemen silinir; 10 dakikadan eski kayıt kullanılmaz (`Date.now()-o.t<600000`); sekme kapanınca silinir | `HM.aktarGonder` / `HM.aktarAl` (Hesaplama Merkezi ortak betiği) |
| `sns-lg` | sessionStorage | Logo açılış animasyonunu oturumda bir kez göstermek (değer `1`) | Sekme kapanınca silinir | `ui_a1plus.py` LOGO_JS |
| `kur-kapat` | localStorage | Hesaplama Merkezi'nde (mobil) "uygulama olarak yükle" önerisi kapatılınca 30 gün göstermemek; değer yalnız bir zaman damgası | Öneri 30 gün gizlenir; değer kullanıcı site verilerini silene kadar kalır | Hesaplama Merkezi kurulum betiği (`Date.now()+30*864e5`) |
| `sns-ihracat-belge-v1` | localStorage | İhracat belgeleri aracındaki taslak: satıcı/alıcı firma bilgileri, fatura ve paket bilgileri, yüklenen logo, kaşe ve imza görselleri, imza yetkilisi adı | Kullanıcı silene kadar (otomatik silme ve "tümünü temizle" düğmesi yok; logo/imza için ayrı "kaldır" düğmeleri var) | `ihracat-belgeleri.html` `kaydet()` |
| `sns-sayma` | localStorage | Büro cihazlarının ziyaretlerini ölçüm dışı bırakmak; yalnız `?sayma=1` bağlantısıyla yazılır, `?sayma=0` ile silinir | Silinene kadar | Ölçüm betiği |
| `hm-…` önbelleği | Cache Storage (Service Worker) | Hesaplama Merkezi sayfaları, kur verisi ve simgelerin hızlı / çevrimdışı açılması | Yeni sürüm yayımlanınca eski önbellek silinir (`activate`) | `hesaplama-merkezi/sw.js` |

**Yeni bulgu:** `sns-ihracat-belge-v1` kişisel veri içerebilir (imza yetkilisi adı, alıcı adres ve iletişim bilgileri, imza görseli) ve süresiz kalıyor. Veri cihazdan çıkmadığı için büro bu veriyi işlemiyor. Yine de ortak bilgisayar uyarısı ve "taslağı temizle" düğmesi önerilir (düğme kod değişikliğidir, ayrıca onaya).

## 2. Önerilen metinler

Değişen yerler: (A) "Çerez Politikası" bölümüne yeni paragraf, (B) Metricool maddesi, (C) üçüncü taraf listesine iki madde, (D) EN/AR/FA'da tekil "ölçüm aracı" ifadesinin çoğula çevrilmesi.

### 2.1 Türkçe

**(A) Cihazınızda saklanan işlevsel bilgiler**
> Bazı sayfalar, yalnızca sizin kullandığınız işlevleri çalıştırmak için tarayıcınızın yerel depolama alanını kullanır. Bu bilgiler sunucumuza, ölçüm araçlarına veya üçüncü taraflara gönderilmez ve sizi tanımlamak ya da izlemek için kullanılmaz:
> - **Hesaplama araçları arası aktarım:** bir araçtan diğerine geçerken girdiğiniz değerler. Hedef sayfa açılınca hemen silinir; en çok 10 dakika geçerlidir.
> - **Logo animasyonu:** animasyonun bu oturumda gösterildiği bilgisi. Sekmeyi kapattığınızda silinir.
> - **Uygulama önerisi:** Hesaplama Merkezi'nde "uygulama olarak yükle" önerisini kapattığınızda, öneriyi 30 gün göstermemek için kaydedilen tarih.
> - **İhracat belgeleri taslağı:** İhracat belgeleri aracına girdiğiniz firma, alıcı, fatura ve paket bilgileri ile yüklediğiniz logo, kaşe ve imza görselleri. Taslağa sonra devam edebilmeniz için, siz silene kadar yalnızca cihazınızda kalır. Ortak kullanılan bir bilgisayarda aracı kullandıktan sonra site verilerini silmenizi öneririz.
> - **Çevrimdışı kullanım:** Hesaplama Merkezi sayfaları ve kur verisi, daha hızlı ve çevrimdışı açılabilmesi için tarayıcı önbelleğinde tutulur; sitenin yeni sürümü yayımlandığında eskisi silinir.
>
> Bu bilgileri tarayıcınızın ayarlarından site verilerini silerek istediğiniz zaman kaldırabilirsiniz.

(`sns-sayma` yalnız büro cihazlarında kullanıldığı için ziyaretçi metnine eklenmedi; istenirse tek cümleyle eklenebilir.)

**(B) Metricool**
> Metricool – toplam ziyaret ve sayfa görüntüleme sayılarının sosyal medya hesaplarımızla birlikte raporlanması. Ziyaretiniz sırasında Metricool'a ziyaret ettiğiniz sayfanın adresi, varsa önceki sayfanın adresi, tarayıcı penceresinin boyutu ve bağlantının doğası gereği IP adresiniz iletilir. Metricool bu bilgileri toplam ziyaret ve sayfa görüntüleme sayılarını oluşturmak, ziyaretin yaklaşık ülke ve bölgesini belirlemek ve aynı gün içinde mükerrer sayımı önlemek için işler. Sağlayıcının koşullarına göre IP adresi en çok 36 saat tanımlanabilir biçimde tutulur, ardından silinir veya geri döndürülemez biçimde anonimleştirilir. Araç çerez veya tarayıcı deposu kullanmaz ve kalıcı ziyaretçi tanımlayıcısı atamaz. Sağlayıcı: Metricool Software, S.L. (İspanya); altyapı: Amazon Web Services EMEA (Lüksemburg).

**(C) Üçüncü taraf hizmetler listesine**
> - **GitHub Pages** – sitenin barındırılması. Sayfaların size iletilebilmesi için IP adresi gibi bağlantı verileri barındırma hizmetinin güvenlik ve işletim kayıtlarında işlenebilir.
> - **Microsoft Forms** – Okuyucu soruları formu. Form Microsoft'un sitesinde açılır; ad veya e-posta istenmez.

### 2.2 English

**(A) Functional information stored on your device**
> Some pages use your browser's local storage only to run features you use yourself. This information is not sent to our server, to the measurement tools or to any third party, and it is not used to identify or track you:
> - **Transfer between calculators:** the values you entered when moving from one calculator to another. Deleted as soon as the target page opens; valid for at most 10 minutes.
> - **Logo animation:** a note that the animation has been shown in this session. Deleted when you close the tab.
> - **App suggestion:** when you close the "install as an app" suggestion in the Calculation Centre, a date is stored so that it is not shown again for 30 days.
> - **Export documents draft:** the company, buyer, invoice and package details and the logo, stamp and signature images you enter in the Export Documents tool. They stay only on your device until you delete them, so that you can continue the draft later. On a shared computer, we recommend clearing the site data after using the tool.
> - **Offline use:** Calculation Centre pages and exchange-rate data are kept in the browser cache so that they open faster and offline; the old copy is deleted when a new version of the site is published.
>
> You can remove this information at any time by clearing the site data in your browser settings.

**(B) Metricool**
> Metricool – reporting total visits and page views together with our social media accounts. During your visit, the address of the page you visit, the address of the previous page (if any), the size of your browser window and, by the nature of the connection, your IP address are sent to Metricool. Metricool processes this information to produce total visit and page-view counts, to determine the approximate country and region of the visit and to avoid counting the same visitor more than once on the same day. According to the provider's terms, the IP address is kept in identifiable form for at most 36 hours and is then deleted or irreversibly anonymised. The tool does not use cookies or browser storage and does not assign a persistent visitor identifier. Provider: Metricool Software, S.L. (Spain); infrastructure: Amazon Web Services EMEA (Luxembourg).

**(C) Third-party services**
> - **GitHub Pages** – hosting of the website. To deliver the pages to you, connection data such as your IP address may be processed in the hosting service's security and operating logs.
> - **Microsoft Forms** – the reader questions form. The form opens on Microsoft's website; no name or e-mail address is requested.

**(D)** "only the cookieless measurement tool listed below is used" → "only the cookieless measurement tools listed below are used".

### 2.3 العربية (ترجمة مقترحة — تحتاج إلى مراجعة لغوية)

**(A) المعلومات الوظيفية المحفوظة على جهازك**
> تستخدم بعض الصفحات مساحة التخزين المحلية في متصفحك فقط لتشغيل الوظائف التي تستخدمها بنفسك. لا تُرسَل هذه المعلومات إلى خادمنا أو إلى أدوات القياس أو إلى أي طرف ثالث، ولا تُستخدم لتحديد هويتك أو تتبعك:
> - **النقل بين أدوات الحساب:** القيم التي أدخلتها عند الانتقال من أداة إلى أخرى. تُحذف فور فتح الصفحة المستهدفة، وتبقى صالحة لمدة أقصاها 10 دقائق.
> - **حركة الشعار:** معلومة تفيد بأن الحركة عُرضت في هذه الجلسة. تُحذف عند إغلاق علامة التبويب.
> - **اقتراح التطبيق:** عند إغلاق اقتراح "التثبيت كتطبيق" في مركز الحسابات، يُحفظ تاريخ حتى لا يظهر الاقتراح مرة أخرى لمدة 30 يوماً.
> - **مسودة مستندات التصدير:** بيانات الشركة والمشتري والفاتورة والطرود، وصور الشعار والختم والتوقيع التي تدخلها في أداة مستندات التصدير. تبقى على جهازك فقط إلى أن تحذفها، لتتمكن من متابعة المسودة لاحقاً. على الحاسوب المشترك ننصح بحذف بيانات الموقع بعد استخدام الأداة.
> - **الاستخدام دون اتصال:** تُحفظ صفحات مركز الحسابات وبيانات أسعار الصرف في ذاكرة المتصفح المؤقتة لتُفتح بسرعة ودون اتصال، وتُحذف النسخة القديمة عند نشر إصدار جديد من الموقع.
>
> يمكنك إزالة هذه المعلومات في أي وقت بحذف بيانات الموقع من إعدادات المتصفح.

**(B) Metricool**
> Metricool – إعداد تقارير بإجمالي الزيارات ومشاهدات الصفحات مع حساباتنا على وسائل التواصل الاجتماعي. أثناء زيارتك يُرسَل إلى Metricool عنوان الصفحة التي تزورها، وعنوان الصفحة السابقة إن وُجد، وحجم نافذة المتصفح، وبحكم طبيعة الاتصال عنوان IP الخاص بك. تعالج Metricool هذه المعلومات لإعداد أعداد الزيارات ومشاهدات الصفحات، وتحديد البلد والمنطقة التقريبيين للزيارة، وتجنب احتساب الزائر نفسه أكثر من مرة في اليوم نفسه. وفقاً لشروط مقدم الخدمة، يُحتفظ بعنوان IP بشكل قابل للتعريف لمدة أقصاها 36 ساعة، ثم يُحذف أو تُزال هويته بشكل لا رجعة فيه. لا تستخدم الأداة ملفات تعريف الارتباط أو تخزين المتصفح، ولا تعيّن معرّفاً دائماً للزائر. مقدم الخدمة: Metricool Software, S.L. (إسبانيا)؛ البنية التحتية: Amazon Web Services EMEA (لوكسمبورغ).

**(C)**
> - **GitHub Pages** – استضافة الموقع. لإيصال الصفحات إليك قد تُعالَج بيانات الاتصال مثل عنوان IP في سجلات الأمان والتشغيل لدى خدمة الاستضافة.
> - **Microsoft Forms** – نموذج أسئلة القراء. يُفتح النموذج على موقع Microsoft، ولا يُطلب الاسم أو البريد الإلكتروني.

**(D)** "أداة القياس المذكورة أدناه التي لا تستخدم" → "أدوات القياس المذكورة أدناه التي لا تستخدم" (مع مطابقة الفعل: "تُستخدم فقط أدوات القياس").

### 2.4 فارسی (ترجمه پیشنهادی — نیازمند بازبینی زبانی)

**(A) اطلاعات کاربردی ذخیره‌شده در دستگاه شما**
> برخی صفحات فقط برای اجرای امکاناتی که خودتان از آن‌ها استفاده می‌کنید، از فضای ذخیره‌سازی محلی مرورگر شما استفاده می‌کنند. این اطلاعات به سرور ما، ابزارهای سنجش یا هیچ شخص ثالثی فرستاده نمی‌شود و برای شناسایی یا ردیابی شما به کار نمی‌رود:
> - **انتقال میان ابزارهای محاسبه:** مقادیری که هنگام رفتن از یک ابزار به ابزار دیگر وارد کرده‌اید. بلافاصله پس از باز شدن صفحه مقصد حذف می‌شود و حداکثر ۱۰ دقیقه معتبر است.
> - **انیمیشن لوگو:** اطلاعی مبنی بر اینکه انیمیشن در این نشست نمایش داده شده است. با بستن زبانه حذف می‌شود.
> - **پیشنهاد نصب برنامه:** وقتی پیشنهاد «نصب به‌عنوان برنامه» را در مرکز محاسبات می‌بندید، تاریخی ذخیره می‌شود تا این پیشنهاد تا ۳۰ روز دوباره نمایش داده نشود.
> - **پیش‌نویس اسناد صادرات:** اطلاعات شرکت، خریدار، فاکتور و بسته‌ها و تصاویر لوگو، مهر و امضایی که در ابزار اسناد صادرات وارد می‌کنید. این اطلاعات تا زمانی که خودتان حذف کنید فقط در دستگاه شما می‌ماند تا بتوانید بعداً پیش‌نویس را ادامه دهید. در رایانه مشترک توصیه می‌کنیم پس از استفاده از ابزار، داده‌های سایت را پاک کنید.
> - **استفاده آفلاین:** صفحات مرکز محاسبات و داده‌های نرخ ارز در حافظه موقت مرورگر نگهداری می‌شوند تا سریع‌تر و بدون اتصال باز شوند؛ با انتشار نسخه جدید سایت، نسخه قدیمی حذف می‌شود.
>
> می‌توانید هر زمان با پاک کردن داده‌های سایت از تنظیمات مرورگر، این اطلاعات را حذف کنید.

**(B) Metricool**
> Metricool – گزارش مجموع بازدیدها و نمایش صفحات همراه با حساب‌های ما در شبکه‌های اجتماعی. هنگام بازدید شما، نشانی صفحه‌ای که بازدید می‌کنید، نشانی صفحه قبلی (در صورت وجود)، اندازه پنجره مرورگر و به اقتضای ماهیت اتصال، نشانی IP شما به Metricool فرستاده می‌شود. Metricool این اطلاعات را برای تهیه آمار مجموع بازدیدها و نمایش صفحات، تعیین کشور و منطقه تقریبی بازدید و جلوگیری از شمارش تکراری یک بازدیدکننده در همان روز پردازش می‌کند. طبق شرایط ارائه‌دهنده، نشانی IP حداکثر ۳۶ ساعت به‌صورت قابل شناسایی نگهداری و سپس حذف یا به‌طور برگشت‌ناپذیر ناشناس می‌شود. این ابزار از کوکی یا فضای ذخیره‌سازی مرورگر استفاده نمی‌کند و شناسه دائمی به بازدیدکننده اختصاص نمی‌دهد. ارائه‌دهنده: Metricool Software, S.L. (اسپانیا)؛ زیرساخت: Amazon Web Services EMEA (لوکزامبورگ).

**(C)**
> - **GitHub Pages** – میزبانی وب‌سایت. برای رساندن صفحات به شما، داده‌های اتصال مانند نشانی IP ممکن است در گزارش‌های امنیتی و عملیاتی سرویس میزبانی پردازش شود.
> - **Microsoft Forms** – فرم پرسش‌های خوانندگان. فرم در وب‌سایت Microsoft باز می‌شود و نام یا ایمیل خواسته نمی‌شود.

**(D)** «ابزار سنجش بدون کوکی که در زیر آمده» → «ابزارهای سنجش بدون کوکی که در زیر آمده‌اند».

## 3. Hukuki değerlendirmeye bırakılanlar (ChatGPT / Serdar Bey)

1. Metricool (İspanya) ve AWS EMEA (Lüksemburg) nedeniyle **yurt dışına aktarım** (KVKK md. 9) açıklaması ve dayanağı. Taslak sağlayıcı ve yer bilgisini veriyor, aktarımın hukuki dayanağını yazmıyor.
2. Ölçüm için işleme şartı (meşru menfaat / açık rıza) ifadesi.
3. "Çerez ya da benzeri teknolojiler kullanmamaktadır" cümlesinin (A) paragrafıyla birlikte okunması: izleme amaçlı kullanım yok, işlevsel yerel depolama var.

## 4. Uygulama planı (onaydan sonra, ayrı dal)

TR → EN → AR/FA metinleri; "Son güncelleme" yayın günü olarak güncellenir.

Test: 119 sayfada harici istek denetimi, axe, gizlilik testi, dört dilde mobil / masaüstü görünüm. Yayın, ChatGPT hukuki ifade denetimi ve Serdar Bey onayından sonra.
